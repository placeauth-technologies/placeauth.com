(() => {
  const blocks = document.getElementById('city-blocks');
  const heights = ['one', 'two', 'three', 'two', 'four', 'one', 'three', 'two', 'one', 'two', 'three', 'one', 'four', 'two', 'one', 'two', 'three', 'one', 'two', 'three', 'one', 'two', 'one', 'four', 'two'];
  const positions = ['2/1', '1/2', '2/2', '3/2', '1/3', '2/3', '3/3', '4/3', '1/4', '2/4', '3/4', '4/4', '1/5', '2/5', '3/5', '4/1', '5/2', '5/3', '5/4', '4/5', '3/1', '4/2', '5/1', '5/5', '4/5'];
  if (blocks) heights.forEach((height, i) => {
    const block = document.createElement('span');
    block.className = `city-block ${height}`;
    block.style.gridArea = positions[i];
    blocks.append(block);
  });

  const toggle = document.querySelector('.mobile-toggle');
  const nav = document.getElementById('mobile-navigation');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const expanded = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!expanded));
      toggle.setAttribute('aria-label', expanded ? 'Open menu' : 'Close menu');
      nav.hidden = expanded;
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      nav.hidden = true;
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open menu');
    }));
  }

  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();