// Draws the page with sliders. The data comes from sliders-data.js, made by website/sliders.py.
(() => {
  const BLUE = "#0072B2";
  const ORANGE = "#D55E00";
  const GREEN = "#009E73";
  const DARK = "#222222";
  const GREY = "#767676";
  const GROUPS = [BLUE, ORANGE, GREEN, "#CC79A7", "#56B4E9", "#E69F00"];

  // What the reader sees, for each part of the slider: [last value, text].
  const NOTES = {
    polynomial: [
      [2, "Too simple. The curve cannot follow the wave, so both errors are high."],
      [4, "About right. The curve is close to the dashed line, and the test error is low."],
      [10, "The training error is lower than before, but the test error is higher. The curve starts to follow the noise."],
      [14, "Too flexible. The curve bends more and more at the ends, where there are few points."],
      [15, "It overfits. This is the lowest training error of all, and the worst test error."],
    ],
    neighbours: [
      [1, "Too wild. Every training point owns the area around it, so the training accuracy is perfect and tells us nothing."],
      [5, "The islands are smaller, but some noisy points still win their area."],
      [51, "About right. The noise loses the vote, and the shape of the moons stays."],
      [151, "Too smooth. So many points vote that the shape of the moons disappears."],
    ],
    tree: [
      [1, "One question makes one straight cut. It is too simple."],
      [4, "A few questions are enough to find the main shape of the moons."],
      [8, "New thin regions appear around a few points. The test accuracy almost does not change."],
      [12, "The tree learns almost all its training points by heart, but it is not better with new points."],
    ],
    boosting: [
      [3, "Just a few small trees. The curve is almost flat."],
      [20, "Each round brings the curve closer to the wave."],
      [60, "About right. The test error is close to its lowest value."],
      [200, "The curve gets small steps that come from the noise, and the test error starts to rise."],
      [500, "It overfits. The training error is very low, and the test error continues to rise."],
    ],
    kmeans: [
      [1, "The start. The four centres are on the left, so the groups make no sense."],
      [5, "The centres travel to the right, each one to the middle of its points."],
      [6, "The centres are almost in their final place, and few points change their group."],
      [8, "No point changes its group any more, so the model has finished."],
    ],
    dbscan: [
      [0.05, "The circle is so small that no point has enough neighbours. Everything is noise."],
      [0.11, "Too small. The moons break into many pieces."],
      [0.19, "It finds the two moons, and the lonely points are noise."],
      [0.35, "Too big. The circle crosses the space between the moons, and they become one group."],
    ],
  };

  const create = (tag, parent, className, text) => {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;
    parent.append(element);
    return element;
  };

  // Prepares a canvas that is sharp on every screen. Returns its context and its size.
  const start = (canvas) => {
    const { width, height } = canvas.getBoundingClientRect();
    const scale = window.devicePixelRatio || 1;
    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(height * scale);
    const context = canvas.getContext("2d");
    context.scale(scale, scale);
    context.fillStyle = "white";
    context.fillRect(0, 0, width, height);
    context.font = `13px ${getComputedStyle(canvas).fontFamily}`;
    return { context, width, height };
  };

  const drawLine = (context, xs, ys, color, dash = [], width = 2.5) => {
    context.beginPath();
    xs.forEach((x, i) => context.lineTo(x, ys[i]));
    context.setLineDash(dash);
    context.strokeStyle = color;
    context.lineWidth = width;
    context.stroke();
    context.setLineDash([]);
  };

  // Blue circles and orange squares, so that the groups do not depend only on the colour.
  const drawPoint = (context, x, y, color, square, size = 4) => {
    context.beginPath();
    if (square) context.rect(x - size * 0.9, y - size * 0.9, size * 1.8, size * 1.8);
    else context.arc(x, y, size, 0, 2 * Math.PI);
    context.fillStyle = color;
    context.fill();
    context.strokeStyle = "white";
    context.lineWidth = 1;
    context.stroke();
  };

  const drawCross = (context, x, y, size, color, width) => {
    context.beginPath();
    context.moveTo(x - size, y - size);
    context.lineTo(x + size, y + size);
    context.moveTo(x + size, y - size);
    context.lineTo(x - size, y + size);
    context.strokeStyle = color;
    context.lineWidth = width;
    context.stroke();
  };

  const charts = {
    map(context, toX, toY, slider, frame, size) {
      if (frame.picture) context.drawImage(frame.picture, 0, 0, size.width, size.height);
      slider.points.forEach(([x, y], i) => {
        const orange = slider.groups[i] === 1;
        drawPoint(context, toX(x), toY(y), orange ? ORANGE : BLUE, orange);
      });
    },

    curve(context, toX, toY, slider, frame) {
      const xs = slider.line.map(toX);
      slider.points.forEach(([x, y]) => drawPoint(context, toX(x), toY(y), BLUE, false));
      drawLine(context, xs, slider.target.map(toY), GREY, [6, 5], 2);
      drawLine(context, xs, frame.learned.map(toY), GREEN, [], 3);
    },

    groups(context, toX, toY, slider, frame) {
      slider.points.forEach(([x, y], i) => {
        const group = frame.groups[i];
        if (group < 0) drawCross(context, toX(x), toY(y), 3, GREY, 1.5);
        else drawPoint(context, toX(x), toY(y), GROUPS[group % GROUPS.length], false);
      });
      (frame.centres || []).forEach(([x, y], i) => {
        drawCross(context, toX(x), toY(y), 9, "white", 10);
        drawCross(context, toX(x), toY(y), 9, DARK, 7);
        drawCross(context, toX(x), toY(y), 8, GROUPS[i], 3.5);
      });
      if (frame.eps) {
        context.beginPath();
        const [x, y] = [toX(-1.2), toY(-0.75)];
        const [radiusX, radiusY] = [toX(-1.2 + frame.eps) - x, y - toY(-0.75 + frame.eps)];
        context.ellipse(x, y, radiusX, radiusY, 0, 0, 2 * Math.PI);
        context.strokeStyle = DARK;
        context.lineWidth = 2;
        context.stroke();
      }
    },

    threshold(context, toX, toY, slider, frame, { width, height }) {
      const cut = toX(frame.value);
      context.fillStyle = "#FBEDE3";
      context.fillRect(cut, 0, width - cut, height);
      slider.probability.forEach((probability, i) => {
        const malignant = slider.malignant[i] === 1;
        // Spread the points up and down, always in the same way.
        const place = ((i * 0.618) % 1) * 0.3 + (malignant ? 0.12 : 0.58);
        drawPoint(context, toX(probability), toY(place), malignant ? ORANGE : BLUE, malignant);
      });
      drawLine(context, [cut, cut], [0, height], DARK, [], 2);
      context.fillStyle = DARK;
      context.fillText("Benign tumours", 10, toY(0.93));
      context.fillText("Malignant tumours", 10, toY(0.47));
      const text = "The model says malignant →";
      const fits = cut + 8 + context.measureText(text).width < width;
      if (fits) context.fillText(text, cut + 8, height - 10);
    },
  };

  // The small chart with two lines: how good is each value of the slider?
  const drawScores = (canvas, lines, current, [low, high]) => {
    const { context, width, height } = start(canvas);
    const [left, right, top, bottom] = [34, 12, 12, 12];
    const last = Math.max(lines[0].values.length - 1, 1);
    const toX = (i) => left + (i / last) * (width - left - right);
    const toY = (value) => {
      const part = (Math.min(value, high) - low) / (high - low);
      return height - bottom - part * (height - top - bottom);
    };
    context.textAlign = "right";
    [low, (low + high) / 2, high].forEach((value) => {
      drawLine(context, [left, width - right], [toY(value), toY(value)], "#E6E6E6", [], 1);
      context.fillStyle = "#555555";
      context.fillText(value.toFixed(value % 1 && (value * 10) % 1 ? 2 : 1), left - 6, toY(value) + 4);
    });
    context.textAlign = "left";
    drawLine(context, [toX(current), toX(current)], [top, height - bottom], "#BBBBBB", [], 1);
    lines.forEach(({ values, color, square }) => {
      drawLine(context, values.map((_, i) => toX(i)), values.map(toY), color, [], 2);
      drawPoint(context, toX(current), toY(values[current]), color, square, 5.5);
    });
  };

  const build = (demo) => {
    const name = demo.dataset.slider;
    const slider = window.SLIDERS[name];
    const position = slider.sliders.map((_, i) => (slider.start ? slider.start[i] : 0));
    const canvas = create("canvas", demo, "slider-chart");
    canvas.setAttribute("role", "img");
    const panel = create("div", demo, "slider-panel");

    const outputs = slider.sliders.map(({ name: setting, values }, i) => {
      const label = create("label", panel, "slider-label");
      create("code", label, "", setting);
      const output = create("output", label);
      const input = create("input", label);
      input.type = "range";
      Object.assign(input, { min: 0, max: values.length - 1, step: 1, value: position[i] });
      input.addEventListener("input", () => {
        position[i] = Number(input.value);
        draw();
      });
      return { input, output };
    });
    const scores = create("div", panel, "slider-scores");
    const scoreCanvas = name in NOTES && !slider.score ? null : create("canvas", panel, "slider-small");
    if (scoreCanvas) scoreCanvas.setAttribute("aria-hidden", "true");
    const note = create("p", panel, "slider-note");
    note.setAttribute("aria-live", "polite");

    const showScore = (text, value, color, square) => {
      const score = create("div", scores);
      if (color) create("span", score, square ? "mark square" : "mark").style.background = color;
      create("span", score, "", `${text} `);
      create("strong", score, "", value);
    };

    const frameNumber = (positions) =>
      positions.reduce((total, p, i) => total * slider.sliders[i].values.length + p, 0);

    // Counts for the threshold: they are simple, so the page can do them.
    const count = (value) => {
      const counts = { found: 0, missed: 0, alarms: 0 };
      slider.probability.forEach((probability, i) => {
        const yes = probability > value;
        if (slider.malignant[i]) counts[yes ? "found" : "missed"] += 1;
        else if (yes) counts.alarms += 1;
      });
      const recall = counts.found / (counts.found + counts.missed);
      const precision = counts.found / Math.max(counts.found + counts.alarms, 1);
      return { ...counts, recall, precision };
    };

    const describe = () => {
      const last = slider.sliders.length - 1;
      const value = slider.sliders[last].values[position[last]];
      if (name === "threshold") {
        const { found, missed, alarms } = count(value);
        return `It finds ${found} of the ${found + missed} malignant tumours, misses ${missed}, and gives ${alarms} false alarms.`;
      }
      if (name === "vectors") {
        const C = slider.sliders[0].values[position[0]];
        const frame = slider.frames[frameNumber(position)];
        if (frame.train < 0.6) return "The model gives the same answer everywhere. Try a larger C.";
        if (value >= 50) return "Each point only looks at itself, so the map is full of islands. It overfits.";
        if (value === 0.01 || (value === 0.1 && C <= 10)) return "The border is almost a straight line. It cannot follow the shape of the moons.";
        if (C * value >= 500) return "The border makes strange turns to get single points right. It starts to overfit.";
        return "The border follows the shape of the moons and ignores most of the noise.";
      }
      return NOTES[name].find(([limit]) => value <= limit)[1];
    };

    const drawSmallChart = () => {
      if (name === "threshold") {
        const all = slider.sliders[0].values.map(count);
        const now = all[position[0]];
        showScore("Recall", now.recall.toFixed(2), ORANGE, true);
        showScore("Precision", now.precision.toFixed(2), BLUE, false);
        const lines = [
          { values: all.map((c) => c.precision), color: BLUE },
          { values: all.map((c) => c.recall), color: ORANGE, square: true },
        ];
        drawScores(scoreCanvas, lines, position[0], [0, 1]);
        return;
      }
      if (!slider.score) {
        const { groups } = slider.frames[position[0]];
        if (name === "dbscan") {
          showScore("Groups", new Set(groups.filter((group) => group >= 0)).size);
          showScore("Points without a group", groups.filter((group) => group < 0).length);
        } else if (position[0] > 0) {
          const before = slider.frames[position[0] - 1].groups;
          const moved = groups.filter((group, i) => group !== before[i]).length;
          showScore("Points that changed their group", moved);
        }
        return;
      }
      const last = slider.sliders.length - 1;
      const row = slider.sliders[last].values.map(
        (_, i) => slider.frames[frameNumber([...position.slice(0, last), i])]
      );
      const now = row[position[last]];
      showScore("Training", now.train.toFixed(3), BLUE, false);
      showScore("Test", now.test.toFixed(3), ORANGE, true);
      const lines = [
        { values: row.map((frame) => frame.train), color: BLUE },
        { values: row.map((frame) => frame.test), color: ORANGE, square: true },
      ];
      drawScores(scoreCanvas, lines, position[last], slider.kind === "map" ? [0.4, 1] : [0, 0.8]);
    };

    function draw() {
      outputs.forEach(({ input, output }, i) => {
        const value = String(slider.sliders[i].values[position[i]]);
        output.textContent = value;
        input.setAttribute("aria-valuetext", value);
      });
      const size = start(canvas);
      const [lowX, highX] = slider.x;
      const [lowY, highY] = slider.y;
      const toX = (x) => ((x - lowX) / (highX - lowX)) * size.width;
      const toY = (y) => (1 - (y - lowY) / (highY - lowY)) * size.height;
      const frame = slider.frames
        ? slider.frames[frameNumber(position)]
        : { value: slider.sliders[0].values[position[0]] };
      charts[slider.kind](size.context, toX, toY, slider, frame, size);

      scores.replaceChildren();
      if (slider.score) create("div", scores, "slider-title", slider.score);
      drawSmallChart();
      note.textContent = describe();
      canvas.setAttribute("aria-label", `Chart. ${note.textContent}`);
    }

    // The maps are small pictures inside the data. They are ready almost at once.
    const pictures = (slider.frames || []).filter((frame) => frame.map);
    pictures.forEach((frame) => {
      const picture = new Image();
      picture.onload = () => {
        frame.picture = picture;
        if (slider.frames[frameNumber(position)] === frame) draw();
      };
      picture.src = frame.map;
    });
    new ResizeObserver(draw).observe(canvas);
  };

  document.querySelectorAll(".slider-demo").forEach(build);
})();
