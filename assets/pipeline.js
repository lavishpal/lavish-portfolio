// Local logo artwork: Devicon v2.17.0 and the CNCF etcd artwork collection.
(function mountPipeline(hero) {
  const tools = [
    ['Kubernetes', 'kubernetes'], ['Docker', 'docker'], ['etcd', 'etcd'],
    ['Argo CD', 'argocd'], ['Terraform', 'terraform'],
    ['AWS', 'amazonwebservices'], ['Google Cloud', 'googlecloud']
  ];
  const stages = [
    ['Plan', 90, 40], ['Code', 270, 25], ['Build', 499, 217],
    ['Test', 692, 205], ['Release', 709, 40], ['Deploy', 529, 25],
    ['Operate', 282, 217], ['Monitor', 100, 205]
  ];
  const figure = document.createElement('figure');
  figure.className = 'pipeline';
  const path = 'M50 116 C50 30 209 20 400 116 S750 202 750 116 S591 30 400 116 S50 202 50 116 Z';
  const nodes = tools.map(([label, file], index) => {
    const phase = index / tools.length;
    return `<g class="pipeline-node"><title>${label}</title>
      <circle r="15"/><image x="-10" y="-10" width="20" height="20" href="assets/pipeline/${file}.svg"/>
      <animateMotion dur="56s" begin="-${phase * 56}s" repeatCount="indefinite" calcMode="paced">
        <mpath href="#pipeline-track"/>
      </animateMotion></g>`;
  }).join('');
  figure.innerHTML = `<svg viewBox="0 0 800 236" role="img" aria-labelledby="pipeline-title pipeline-description">
    <title id="pipeline-title">Continuous integration and delivery</title>
    <desc id="pipeline-description">Kubernetes, Docker, etcd, Argo CD, Terraform, AWS and Google Cloud follow an infinity loop from planning and building through release, deployment, operations and monitoring.</desc>
    <path id="pipeline-track" d="${path}" fill="none" stroke="#617389" stroke-width="1.4"/>
    <use class="pipeline-light" href="#pipeline-track" fill="none" stroke="#afc3c7" stroke-width="2" stroke-dasharray="2 6 16 210" stroke-linecap="round"/>
    ${stages.map(([name,x,y]) => `<text x="${x}" y="${y}">${name}</text>`).join('')}
    ${nodes}</svg><button type="button" class="pipeline-control" aria-label="Pause pipeline animation" title="Pause pipeline animation">Ⅱ</button>`;
  hero.append(figure);

  const svg = figure.querySelector('svg');
  const track = svg.querySelector('#pipeline-track');
  const labels = svg.querySelectorAll('text');
  const movingNodes = svg.querySelectorAll('.pipeline-node');
  const compact = matchMedia('(max-width: 1024px)');

  function fitOrbit() {
    const { width, height } = figure.getBoundingClientRect();
    if (!width || !height) return;
    let route = path;
    let positions = stages;
    let nodeScale = 1;
    let viewBox = '0 0 800 236';
    if (compact.matches) {
      // Work in CSS pixels so labels and circular logos retain their proportions.
      viewBox = `0 0 ${width} ${height}`;
      const left = 20, right = width - left, top = 46, bottom = height - 68;
      const cx = width / 2, cy = (top + bottom) / 2;
      const dx = (right - left) * .43, dy = (bottom - top) * .47;
      route = `M${left} ${cy}
        C${left} ${cy - dy} ${cx - dx} ${top} ${cx} ${top}
        S${right} ${cy - dy} ${right} ${cy}
        S${cx + dx} ${bottom} ${cx} ${bottom}
        S${left} ${cy + dy} ${left} ${cy} Z`;
      nodeScale = Math.min(1, width / 430);
      positions = stages.map(([name, x, y]) => [name, x * width / 800, y < 116 ? top - 22 : bottom + 30]);
    }
    svg.setAttribute('viewBox', viewBox);
    track.setAttribute('d', route);
    positions.forEach(([, x, y], i) => {
      labels[i].setAttribute('x', x);
      labels[i].setAttribute('y', y);
    });
    movingNodes.forEach(node => {
      for (const shape of node.querySelectorAll('circle, image')) {
        shape.setAttribute('transform', `scale(${nodeScale})`);
      }
    });
  }
  new ResizeObserver(fitOrbit).observe(figure);
  compact.addEventListener('change', fitOrbit);
  fitOrbit();

  const control = figure.querySelector('button');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let paused = false;
  let visible = true;
  function sync() {
    const stopped = paused || preference.matches || !visible || document.hidden;
    if (stopped) svg.pauseAnimations();
    else svg.unpauseAnimations();
    figure.classList.toggle('pipeline-paused', stopped);
    control.hidden = preference.matches;
    const label = paused ? 'Resume pipeline animation' : 'Pause pipeline animation';
    control.setAttribute('aria-label', label);
    control.title = label;
    control.textContent = paused ? '▶' : 'Ⅱ';
  }
  control.addEventListener('click', () => { paused = !paused; sync(); });
  preference.addEventListener('change', sync);
  document.addEventListener('visibilitychange', sync);
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; sync(); }).observe(figure);
  }
  sync();
})(document.querySelector('.hero#about'));
