"""Prepare the data of the page with sliders.

    pip install -r requirements.txt
    python website/sliders.py

The page cannot run Python. So this script trains every model of the page and saves the
results in website/_static/sliders-data.js. Run it again only if you change a slider.
"""

import base64
import io
import json
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from sklearn.cluster import DBSCAN, KMeans
from sklearn.datasets import load_breast_cancer, make_blobs, make_moons
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

RESULT = Path(__file__).parent / "_static" / "sliders-data.js"
BLUE_ORANGE = LinearSegmentedColormap.from_list("", ["#0072B2", "white", "#D55E00"])
MAP_SIZE = (240, 180)


def rounded(values, decimals=3):
    return np.round(np.asarray(values, dtype=float), decimals).tolist()


def two_moons():
    X, y = make_moons(n_samples=400, noise=0.3, random_state=0)
    return X, *train_test_split(X, y, test_size=0.5, random_state=42)


def draw_map(values):
    """Turn a grid of values from 0 to 1 into a small picture, as text for the page."""
    colours = BLUE_ORANGE(np.round(values * 32) / 32)[:, :, :3]
    colours = 1 - 0.6 * (1 - colours)  # pale, so that the points stand out
    image = Image.fromarray((colours[::-1] * 255).round().astype("uint8"))
    file = io.BytesIO()
    image.quantize(64).save(file, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(file.getvalue()).decode()


def classifier_slider(models):
    """Train each model on the two moons and save its map and its accuracy."""
    X, X_train, X_test, y_train, y_test = two_moons()
    low, high = X.min(axis=0) - 0.3, X.max(axis=0) + 0.3
    grid_x, grid_y = np.meshgrid(
        *[np.linspace(low[i], high[i], MAP_SIZE[i]) for i in range(2)]
    )
    grid = np.column_stack([grid_x.ravel(), grid_y.ravel()])
    frames = []
    for model in models:
        model.fit(X_train, y_train)
        if hasattr(model, "predict_proba"):
            values = model.predict_proba(grid)[:, 1]
        else:  # the distance to the border, where the street goes from -1 to 1
            values = (model.decision_function(grid).clip(-1, 1) + 1) / 2
        frames.append(
            {
                "map": draw_map(values.reshape(grid_x.shape)),
                "train": round(model.score(X_train, y_train), 3),
                "test": round(model.score(X_test, y_test), 3),
            }
        )
    return {
        "kind": "map",
        "x": rounded([low[0], high[0]]),
        "y": rounded([low[1], high[1]]),
        "points": rounded(X_train, 2),
        "groups": y_train.tolist(),
        "score": "Accuracy",
        "frames": frames,
    }


def nearest_neighbours():
    values = [1, 3, 5, 9, 15, 25, 35, 51, 75, 101, 151]
    slider = classifier_slider([KNeighborsClassifier(n_neighbors=k) for k in values])
    return slider | {"sliders": [{"name": "n_neighbors", "values": values}]}


def support_vectors():
    all_c, all_gamma = [0.01, 0.1, 1, 10, 100, 1000], [0.01, 0.1, 1, 5, 10, 50, 100]
    slider = classifier_slider([SVC(C=C, gamma=g) for C in all_c for g in all_gamma])
    names = [{"name": "C", "values": all_c}, {"name": "gamma", "values": all_gamma}]
    return slider | {"sliders": names, "start": [1, 1]}


def decision_tree():
    values = list(range(1, 13))
    slider = classifier_slider(
        [DecisionTreeClassifier(max_depth=depth, random_state=0) for depth in values]
    )
    return slider | {"sliders": [{"name": "max_depth", "values": values}]}


def curve_slider(name, values, points, lines, train_errors, test_errors):
    x_line = np.linspace(-1, 1, 201)
    return {
        "kind": "curve",
        "x": [-1.05, 1.05],
        "y": [-2, 2],
        "points": rounded(points, 2),
        "line": rounded(x_line),
        "target": rounded(np.sin(np.pi * x_line)),
        "score": "Error (RMSE)",
        "sliders": [{"name": name, "values": values}],
        "frames": [
            {
                "learned": rounded(line.clip(-9, 9), 2),
                "train": round(train, 3),
                "test": round(test, 3),
            }
            for line, train, test in zip(lines, train_errors, test_errors, strict=True)
        ],
    }


def polynomial():
    rng = np.random.default_rng(0)
    x = rng.uniform(-1, 1, size=(50, 1))
    y = np.sin(np.pi * x[:, 0]) + rng.normal(scale=0.3, size=50)
    X_train, X_test, y_train, y_test = train_test_split(
        x, y, test_size=0.5, random_state=42
    )
    x_line = np.linspace(-1, 1, 201).reshape(-1, 1)
    degrees = list(range(1, 16))
    lines, train_errors, test_errors = [], [], []
    for degree in degrees:
        model = make_pipeline(
            PolynomialFeatures(degree, include_bias=False), LinearRegression()
        ).fit(X_train, y_train)
        lines.append(model.predict(x_line))
        train_errors.append(root_mean_squared_error(y_train, model.predict(X_train)))
        test_errors.append(root_mean_squared_error(y_test, model.predict(X_test)))
    points = np.column_stack([X_train[:, 0], y_train])
    return curve_slider("degree", degrees, points, lines, train_errors, test_errors)


def gradient_boosting():
    rng = np.random.default_rng(0)

    def make_wave(n_points):
        x = np.sort(rng.uniform(-1, 1, size=(n_points, 1)), axis=0)
        return x, np.sin(np.pi * x[:, 0]) + rng.normal(scale=0.3, size=n_points)

    x_train, y_train = make_wave(100)
    x_test, y_test = make_wave(500)
    x_line = np.linspace(-1, 1, 201).reshape(-1, 1)
    model = GradientBoostingRegressor(n_estimators=500, max_depth=2, random_state=0)
    model.fit(x_train, y_train)
    rounds = [1, 2, 3, 5, 8, 12, 20, 30, 41, 60, 100, 200, 350, 500]

    def stages(x):
        predictions = list(model.staged_predict(x))
        return [predictions[n - 1] for n in rounds]

    points = np.column_stack([x_train[:, 0], y_train])
    train_errors = [root_mean_squared_error(y_train, p) for p in stages(x_train)]
    test_errors = [root_mean_squared_error(y_test, p) for p in stages(x_test)]
    return curve_slider(
        "n_estimators", rounds, points, stages(x_line), train_errors, test_errors
    )


def k_means():
    middles = np.array([[-5.0, -2.0], [-1.0, 3.0], [2.0, -3.0], [6.0, 3.0]])
    X, _ = make_blobs(n_samples=400, centers=middles, cluster_std=1.1, random_state=0)
    centres = X[np.argsort(X[:, 0])[:4]]
    frames = []
    for _ in range(8):
        closest = np.linalg.norm(X[:, None] - centres, axis=2).argmin(axis=1)
        frames.append({"groups": closest.tolist(), "centres": rounded(centres, 2)})
        step = KMeans(n_clusters=4, init=centres, n_init=1, max_iter=1).fit(X)
        centres = step.cluster_centers_
    return {
        "kind": "groups",
        "x": [-9, 10],
        "y": [-7, 7.25],
        "points": rounded(X, 2),
        "sliders": [{"name": "step", "values": list(range(1, 9))}],
        "frames": frames,
    }


def dbscan():
    rng = np.random.default_rng(0)
    moons, _ = make_moons(n_samples=400, noise=0.06, random_state=0)
    X = np.vstack([moons, rng.uniform([-1.6, -1.1], [2.6, 1.6], size=(40, 2))])
    values = [0.05, 0.07, 0.09, 0.11, 0.13, 0.15, 0.17, 0.19, 0.21, 0.24, 0.27, 0.35]
    frames = [
        {"groups": DBSCAN(eps=eps, min_samples=8).fit_predict(X).tolist(), "eps": eps}
        for eps in values
    ]
    return {
        "kind": "groups",
        "x": [-1.75, 2.75],  # the same scale in x and y, so that the circle is round
        "y": [-1.4375, 1.9375],
        "points": rounded(X, 2),
        "sliders": [{"name": "eps", "values": values}],
        "start": [2],
        "frames": frames,
    }


def threshold():
    cancer = load_breast_cancer(as_frame=True)
    X = cancer.data[["mean texture", "mean smoothness"]]
    y = (cancer.target == 0).astype(int)  # 1 is malignant
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.5, random_state=10, stratify=y
    )
    model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
    return {
        "kind": "threshold",
        "x": [-0.03, 1.03],
        "y": [0, 1],
        "probability": rounded(model.predict_proba(X_test)[:, 1], 4),
        "malignant": y_test.tolist(),
        "sliders": [{"name": "threshold", "values": rounded(np.arange(1, 20) / 20, 2)}],
        "start": [9],
    }


if __name__ == "__main__":
    sliders = {
        "polynomial": polynomial(),
        "neighbours": nearest_neighbours(),
        "vectors": support_vectors(),
        "tree": decision_tree(),
        "boosting": gradient_boosting(),
        "kmeans": k_means(),
        "dbscan": dbscan(),
        "threshold": threshold(),
    }
    text = json.dumps(sliders, separators=(",", ":"))
    RESULT.write_text(f"window.SLIDERS = {text};\n", encoding="utf-8")
    print(f"{RESULT.name}: {RESULT.stat().st_size / 1000:.0f} kB")
    for name, slider in sliders.items():
        print(f"  {name}: {len(json.dumps(slider)) / 1000:.0f} kB")
