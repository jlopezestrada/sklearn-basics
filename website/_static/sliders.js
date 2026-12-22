// Draws the page with sliders. The data comes from sliders-data.js, made by website/sliders.py,
// and the texts of both languages are in sliders-text.js.
(() => {
  const BLUE = "#0072B2";
  const ORANGE = "#D55E00";
  const GREEN = "#009E73";
  const DARK = "#222222";
  const GREY = "#767676";
  const GROUPS = [BLUE, ORANGE, GREEN, "#CC79A7", "#56B4E9", "#E69F00"];

  const TEXT = window.SLIDER_TEXT[document.documentElement.lang] || window.SLIDER_TEXT.en;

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
      context.fillText(TEXT.benign, 10, toY(0.93));
      context.fillText(TEXT.malignant, 10, toY(0.47));
      const text = TEXT.saysMalignant;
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
      create("code", label, "", TEXT.settings[setting] || setting);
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
    const scoreCanvas = name in TEXT.notes && !slider.score ? null : create("canvas", panel, "slider-small");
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
        return TEXT.threshold(found, found + missed, missed, alarms);
      }
      if (name === "vectors") {
        const C = slider.sliders[0].values[position[0]];
        const frame = slider.frames[frameNumber(position)];
        if (frame.train < 0.6) return TEXT.vectors.same;
        if (value >= 50) return TEXT.vectors.islands;
        if (value === 0.01 || (value === 0.1 && C <= 10)) return TEXT.vectors.straight;
        if (C * value >= 500) return TEXT.vectors.strange;
        return TEXT.vectors.good;
      }
      return TEXT.notes[name].find(([limit]) => value <= limit)[1];
    };

    const drawSmallChart = () => {
      if (name === "threshold") {
        const all = slider.sliders[0].values.map(count);
        const now = all[position[0]];
        showScore(TEXT.recall, now.recall.toFixed(2), ORANGE, true);
        showScore(TEXT.precision, now.precision.toFixed(2), BLUE, false);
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
          showScore(TEXT.groups, new Set(groups.filter((group) => group >= 0)).size);
          showScore(TEXT.noise, groups.filter((group) => group < 0).length);
        } else if (position[0] > 0) {
          const before = slider.frames[position[0] - 1].groups;
          const moved = groups.filter((group, i) => group !== before[i]).length;
          showScore(TEXT.moved, moved);
        }
        return;
      }
      const last = slider.sliders.length - 1;
      const row = slider.sliders[last].values.map(
        (_, i) => slider.frames[frameNumber([...position.slice(0, last), i])]
      );
      const now = row[position[last]];
      showScore(TEXT.training, now.train.toFixed(3), BLUE, false);
      showScore(TEXT.test, now.test.toFixed(3), ORANGE, true);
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
      if (slider.score) create("div", scores, "slider-title", TEXT.scores[slider.score]);
      drawSmallChart();
      note.textContent = describe();
      canvas.setAttribute("aria-label", `${TEXT.chart} ${note.textContent}`);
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
