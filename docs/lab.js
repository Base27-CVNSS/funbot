// Copyright (c) 2026 Long Ngo. SPDX-License-Identifier: MIT
// Independent illustration of ideal differential drive. No connection to hardware.
(() => {
  const $ = id => document.getElementById(id);
  let x, y, heading, route;
  function step(left, right) {
    if (!left && !right) {
      x = 220; y = 160; heading = 0;
      route = ['220,160'];
    } else if (left === right) {
      const angle = heading * Math.PI / 180;
      const u = x + 40 * Math.sin(angle);
      const v = y - 40 * Math.cos(angle);
      if (u < 28 || u > 412 || v < 28 || v > 252) {
        $('reading').textContent = 'Đã đến mép vùng thử. Hãy xoay hoặc đặt lại.';
        return;
      }
      x = u; y = v; route.push(x.toFixed(2)+','+y.toFixed(2));
      if (route.length > 250) route.shift();
    } else {
      heading = (heading + (left - right)*22.5 + 360) % 360;
    }
    $('trail').setAttribute('points',route.join(' '));
    $('robot').setAttribute('transform','translate('+x+' '+y+') rotate('+heading+')');
    const direction = v => v > 0 ? 'tiến' : v < 0 ? 'lùi' : 'dừng';
    $('reading').textContent = 'Bánh trái '+direction(left)+' · Bánh phải '+direction(right)+' · Hướng '+heading+'°';
  }
  document.querySelectorAll('[data-motion]').forEach(b => {
    b.addEventListener('click', () => step(...b.dataset.motion.split(',').map(Number)));
  });
  step(0,0);
})();
