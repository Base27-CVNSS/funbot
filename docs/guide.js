// Copyright (c) 2026 Long Ngo · SPDX-License-Identifier: MIT
'use strict';
const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const steps = all('.steps a'), chapters = all('article'), parts = all('.bom input');
const key = 'funbot-v1';
let current = 0, checked = new Set();
const temporary = () => $('#saveStatus').textContent = 'Trình duyệt chặn lưu tiến độ. Các dấu chọn chỉ có hiệu lực đến khi tải lại trang.';
try { checked = new Set(JSON.parse(localStorage.getItem(key) || '[]')); }
catch { temporary(); }
function renderProgress() {
  const total = chapters.filter(ch => checked.has(ch.id)).length;
  $('#count').textContent = total + '/6 bước';
  $('progress').value = total;
  $('#done').checked = checked.has(chapters[current].id);
  parts.forEach(p => p.checked = checked.has(p.id));
  $('#stock').textContent = parts.filter(p => p.checked).length + '/' + parts.length + ' mục';
  steps.forEach((s,i) => {
    const done = checked.has(chapters[i].id);
    s.classList.toggle('complete',done);
    s.querySelector('small').textContent = done ? '✓' : '0' + (i+1);
  });
}
function save(id,value) {
  if(value) checked.add(id); else checked.delete(id);
  try { localStorage.setItem(key, JSON.stringify([...checked])); }
  catch { temporary(); }
  renderProgress();
}
parts.forEach(p => p.onchange = () => save(p.id,p.checked));
$('#done').onchange = e => save(chapters[current].id,e.target.checked);
function selectStep(index) {
  current = index;
  chapters.forEach((ch,i) => {
    ch.hidden = index !== i;
    if (i === index) steps[i].setAttribute('aria-current','step');
    else steps[i].removeAttribute('aria-current');
  });
  $('#prev').hidden = index === 0;
  $('#next').href = steps[index+1]?.hash || '#dieu-khien';
  $('#next').firstChild.textContent = index === 5 ? 'Điều khiển' : 'Bước tiếp theo';
  renderProgress();
}
$('#prev').onclick = () => { if(current) location.hash = steps[current-1].hash; };
function route() {
  const index = steps.findIndex(s => s.hash === location.hash);
  if (index >= 0) {
    selectStep(index);
    $('.steps').scrollIntoView();
  } else if (!location.hash) window.scrollTo(0,0);
}
const menu = $('#menu');
function toggleMenu(open) {
  $('nav').classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
  menu.setAttribute('aria-label',open ? 'Đóng mục lục' : 'Mở mục lục');
}
menu.onclick = () => toggleMenu(!$('nav').classList.contains('open'));
document.addEventListener('keydown',e => {if(e.key==='Escape')toggleMenu(false)});
document.addEventListener('click',e => {
  const a = e.target.closest('a');
  if (a || !e.target.closest('#nav')) toggleMenu(false);
  if(a && steps.some(s => s.hash === a.hash) && a.hash === location.hash) {
    e.preventDefault();route();
  }
});
const sections = all('main > section'), links = all('nav a');
function updateNav() {
  const active = sections.filter(s => s.getBoundingClientRect().top <= 140).pop() || sections[0];
  const bottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
  links.forEach(a => a.classList.toggle('active',a.hash === (bottom?'#hoi-dap':'#'+active.id)));
}
window.addEventListener('scroll',updateNav,{passive:true});
window.addEventListener('hashchange',route);
selectStep(0);
route();
updateNav();
let openStates;
window.addEventListener('beforeprint',()=>{
  openStates=all('details').map(d=>d.open);
  all('details').forEach(d=>d.open=true);
});
window.addEventListener('afterprint',()=>all('details').forEach((d,i)=>d.open=openStates[i]));
$('#print').onclick = () => window.print();
for (const code of all('pre code')) {
  const button = document.createElement('button');
  button.textContent='Sao chép';
  button.onclick=async()=>{
    try { await navigator.clipboard.writeText(code.textContent);button.textContent='Đã chép'; }
    catch {
      const selection = window.getSelection(), r = document.createRange();
      r.selectNodeContents(code); selection.removeAllRanges();selection.addRange(r);
      button.textContent='Ctrl/Cmd+C';
    }
    setTimeout(()=>button.textContent='Sao chép',2200);
  };
  code.after(button);
}
