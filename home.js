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
})();
