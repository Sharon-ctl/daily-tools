(function () {
  const button = document.getElementById('egg'), ghost = document.getElementById('ghost');
  let taps = 0;
  button.addEventListener('click', () => {
    taps++;
    if (taps < 3) return;
    ghost.hidden = !ghost.hidden;
    ghost.textContent = ghost.hidden ? '' : '👻 Boo! You found the night shift. Switch off that extra fan.';
    taps = 2;
  });

  // Scroll animation: each block drifts up and fades in as you scroll to it.
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const items = [...document.querySelectorAll('.story > *')].map(el => ({ el, now: 0, y: 0 }));
  let running = false;

  function target(item) {
    if (item.el.contains(document.activeElement)) return 1;
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 2) return 1;
    const top = item.el.getBoundingClientRect().top - item.y; // position without our shift
    return Math.min(1, Math.max(0, (innerHeight - top) / (innerHeight * 0.55)));
  }

  function frame() {
    let moving = false;
    for (const item of items) {
      const goal = target(item);
      item.now += (goal - item.now) * 0.07; // ease slowly towards the scroll position
      if (Math.abs(goal - item.now) < 0.002) item.now = goal;
      else moving = true;
      item.y = (1 - item.now) * 90;
      item.el.style.opacity = item.now;
      item.el.style.transform = `translateY(${item.y}px) scale(${0.94 + 0.06 * item.now})`;
    }
    running = moving;
    if (moving) requestAnimationFrame(frame);
  }

  function wake() {
    if (!running) { running = true; requestAnimationFrame(frame); }
  }
  addEventListener('scroll', wake, { passive: true });
  addEventListener('resize', wake);
  addEventListener('focusin', wake);
  document.getElementById('egg').addEventListener('click', wake);
  wake();
})();
