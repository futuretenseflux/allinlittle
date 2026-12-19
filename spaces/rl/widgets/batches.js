const PAYOFF = 20;
const CHANCE = 1 / 20;
const FIRST_SIZE = 10;
const MAX_SIZE = 50;
const AXIS_END = 8;

const mean = (hits, size) => PAYOFF * hits / size;
const number = value => {
  const rounded = Number(value.toFixed(2));
  return rounded === value ? `${rounded}` : `≈${rounded}`;
};
const percent = value => value > 0 && value < 0.0005 ? '<0.05%' : `${(100 * value).toFixed(1)}%`;

// Adjacent probabilities differ by the ratio of their binomial coefficients and odds.
function probabilities(size) {
  const chances = [(1 - CHANCE) ** size];
  for (let hits = 1; hits <= size; hits++) {
    chances.push(chances[hits - 1] * (size - hits + 1) / hits * CHANCE / (1 - CHANCE));
  }
  return chances;
}

export default function (stage, props, { S, H, board, scrub, word, say, tween }) {
  const width = 282;
  const sample = board(width, 108);
  const chart = board(width, 224);
  for (const svg of [sample, chart]) {
    Object.assign(svg.style, { display: 'block', width: '100%', maxWidth: `${width}px`, height: 'auto' });
  }
  const figures = H('div', {
    style: 'display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,14rem),1fr));align-items:center;justify-items:center;gap:.8rem'
  }, sample);
  const live = H('span', {
    role: 'status', style: 'position:absolute;width:1px;height:1px;clip-path:inset(50%);overflow:hidden;white-space:nowrap'
  });
  const zeroChance = H('span', { class: 't-blue' });
  const result = say(zeroChance, ' of batches have mean zero. Both choices have expected payoff 1.');

  let size = FIRST_SIZE;
  let draws = Array(FIRST_SIZE).fill(0);
  let batch = 0;
  let revealed = false;
  let chances = probabilities(size);

  function drawBatch() {
    // Keep a single run so a size change reads a shorter or longer prefix.
    draws = Array.from({ length: MAX_SIZE }, () => Math.random() < CHANCE ? PAYOFF : 0);
    batch++;
    paint();
  }

  const count = scrub({
    value: size, min: 1, max: MAX_SIZE, label: 'Draws per batch',
    onChange(value) {
      size = value;
      chances = probabilities(size);
      if (batch === 0) drawBatch();
      else paint();
    }
  });
  const controls = say('Set the batch size to ', count, ' or ', word('draw a new batch', drawBatch), '.');
  controls.hidden = result.hidden = true;

  function reveal() {
    revealed = true;
    controls.hidden = result.hidden = false;
    chart.style.opacity = 0;
    figures.append(chart);
    paint();
    count.focus({ preventScroll: true });
    prediction.hidden = true;
    tween(340, progress => { chart.style.opacity = progress; });
  }

  const prediction = say('Do more than half of ten-draw batches have mean zero? ',
    word('Yes', reveal), ' or ', word('no', reveal), '.');
  stage.append(figures, prediction, controls, result, live);

  const text = (x, y, value, cls = '', anchor = 'middle') =>
    S('text', { x, y, class: cls, 'text-anchor': anchor }, value);
  const line = (x1, y1, x2, y2, cls) => S('line', { x1, y1, x2, y2, class: cls });

  function paintSample(values, sampleMean) {
    const heading = batch ? `Batch ${batch}` : 'Example batch';
    const lastRow = Math.ceil(size / 10);
    const footer = 83 + (lastRow - 1) * 24;
    sample.setAttribute('viewBox', `0 0 ${width} ${footer + 17}`);
    sample.setAttribute('aria-label', `${heading}. Payoffs ${values.join(', ')}. Mean ${number(sampleMean)}.`);
    const labels = values.map((value, index) => {
      const row = Math.floor(index / 10);
      const items = Math.min(10, values.length - row * 10);
      const x = width / 2 + (index % 10 - (items - 1) / 2) * 25;
      return text(x, 52 + row * 24, value, value ? 't-red' : '');
    });
    sample.replaceChildren(text(width / 2, 18, heading), ...labels,
      line(33, footer - 20, width - 33, footer - 20, 's-ghost'),
      text(width / 2, footer, `Batch mean ${number(sampleMean)}`, 't-red'));
  }

  function paintChart(sampleMean) {
    const top = 39, base = 151, left = 50, right = 229, tailX = 261;
    const x = value => left + value / AXIS_END * (right - left);
    const y = chance => base - chance * (base - top);
    const barWidth = Math.min(19, (x(mean(1, size)) - left) * .7);
    const points = [];
    let tail = 0;
    chances.forEach((chance, hits) => {
      const value = mean(hits, size);
      if (value <= AXIS_END) points.push({ center: x(value), value, chance, span: barWidth });
      else tail += chance;
    });
    points.push({ center: tailX, value: null, chance: tail, span: 14 });

    const grid = [1, .5, 0].flatMap(chance => [
      text(left - 11, y(chance) + 5, `${100 * chance}%`, 'small soft', 'end'),
      line(left - 7, y(chance), right + 10, y(chance), chance ? 's-ghost' : 's-ink')
    ]);
    const bars = points.map(({ center, value, chance, span }) => S('rect', {
      x: center - span / 2, y: y(chance), width: span, height: base - y(chance), class: 'blue'
    }, S('title', {}, value === null ? `Mean over ${AXIS_END}, ${percent(chance)}` : `Mean ${number(value)}, ${percent(chance)}`)));
    const marker = sampleMean > AXIS_END ? tailX : x(sampleMean);
    const diamond = (cx, cy) => S('polygon', {
      points: `${cx},${cy - 4} ${cx + 4},${cy} ${cx},${cy + 4} ${cx - 4},${cy}`, class: 'red'
    });
    const expected = x(PAYOFF * CHANCE);
    chart.setAttribute('aria-label', `Calculated chances of batch means for ${size} independent draws. ` +
      `Mean zero has probability ${percent(chances[0])}. The expected mean is 1. ` +
      `The shown batch has mean ${number(sampleMean)}. Means over ${AXIS_END} are grouped together.`);
    chart.replaceChildren(
      text(width / 2, 18, 'Chances of batch means'),
      ...grid, line(tailX - 9, base, tailX + 9, base, 's-ink'), ...bars,
      line(expected, top, expected, base, 's-gold dash'), diamond(marker, base + 8),
      ...[0, 2, 4, 6, 8].map(value => text(x(value), 179, value, 'small')),
      text(tailX, 179, '> 8', 'small'), text(width / 2, 198, 'Batch mean', 'small it'),
      diamond(48, 216), text(58, 221, 'This batch', 'small', 'start'),
      line(141, 216, 163, 216, 's-gold dash'), text(170, 221, 'Expected mean', 'small', 'start')
    );
  }

  function paint() {
    const values = draws.slice(0, size);
    const sampleMean = mean(values.filter(Boolean).length, size);
    paintSample(values, sampleMean);
    if (!revealed) return;
    paintChart(sampleMean);
    zeroChance.textContent = percent(chances[0]);
    live.textContent = `${batch ? `Batch ${batch}` : 'Example batch'} of ${size} has mean ${number(sampleMean)}. ` +
      `${percent(chances[0])} of batches have mean zero. Both choices have expected payoff 1.`;
  }

  paint();
}
