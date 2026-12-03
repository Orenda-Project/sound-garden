"""The in-page machine check shared by tools/ui_audit.py and tests/test_ui_checks.py. JS is an arrow function that returns
{vp, step, overflow:[...], tiny:[...], targets:[...], contrast:[...]} for the page as it is right now."""
JS = r"""() => {
  const VW = document.documentElement.clientWidth, VH = innerHeight;
  const vis = (e, r, s) => r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && +s.opacity > 0.05 && !e.closest('[hidden],[aria-hidden="true"]:not(button)') && !e.closest('svg:not(:root)') ;
  const sel = (e) => (e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (typeof e.className === 'string' && e.className ? '.' + e.className.trim().split(/\s+/).slice(0, 2).join('.') : '')).slice(0, 60);
  const out = { vp: VW + 'x' + VH, step: ((document.querySelector('.screen') || {dataset: {}}).dataset.step) || '', overflow: [], tiny: [], targets: [], contrast: [] };
  if (document.documentElement.scrollWidth > VW + 1) out.overflow.push('page scrollWidth ' + document.documentElement.scrollWidth + ' > ' + VW);
  const parse = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = (c) => { const f = (v) => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c.r) + .7152 * f(c.g) + .0722 * f(c.b); };
  const bgOf = (e) => { let acc = null; for (let p = e; p; p = p.parentElement) { const s = getComputedStyle(p); if (s.backgroundImage !== 'none') return null; const c = parse(s.backgroundColor); if (c && c.a > 0) { if (c.a >= .98) return acc ? mix(acc, c) : c; acc = acc ? mix(acc, c) : c; } } const w = { r: 255, g: 255, b: 255, a: 1 }; return acc ? mix(acc, w) : w; };
  const mix = (top, bot) => { const a = top.a; return { r: top.r * a + bot.r * (1 - a), g: top.g * a + bot.g * (1 - a), b: top.b * a + bot.b * (1 - a), a: 1 }; };
  const clipped = (e) => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) { const s = getComputedStyle(p); if (/(hidden|auto|scroll|clip)/.test(s.overflowX)) { const pr = p.getBoundingClientRect(); const r = e.getBoundingClientRect(); if (r.right > pr.right + 1 || r.left < pr.left - 1) return true; } } return false; };
  const seenText = new Set();
  for (const e of document.body.querySelectorAll('*')) {
    const s = getComputedStyle(e), r = e.getBoundingClientRect();
    if (!vis(e, r, s)) continue;
    if (s.position !== 'fixed' && (r.right > VW + 6 || r.left < -6) && !clipped(e) && !e.closest('[data-offscreen],.sr-only,.visually-hidden')) {
      const own = e.closest('.screen,.home,.onboard') ? true : true; if (own && out.overflow.length < 8) out.overflow.push(sel(e) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
    }
    const hasText = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length);
    if (hasText && !e.closest('svg')) {
      const fs = parseFloat(s.fontSize);
      if (fs < 12 && out.tiny.length < 8) out.tiny.push(sel(e) + ' ' + fs + 'px');
      const fg = parse(s.color), bg = bgOf(e);
      if (fg && bg) {
        const fa = fg.a < 1 ? mix(fg, bg) : fg, L1 = lum(fa), L2 = lum(bg), ratio = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
        const large = fs >= 24 || (fs >= 18.66 && +s.fontWeight >= 700), need = large ? 3 : 4.5;
        const dis = e.closest('[disabled],[aria-disabled="true"],.locked,.dim');
        const k = sel(e) + fs; if (ratio < need && !dis && !seenText.has(k) && out.contrast.length < 10) { seenText.add(k); out.contrast.push(sel(e) + ' ' + ratio.toFixed(2) + ' need ' + need); }
      }
    }
    if (e.matches('button, a[href], [role=button], input:not([type=hidden]), select, textarea, summary, .tilebtn, .opt-pick') && !e.disabled) {
      if (e.matches('a') && !e.closest('nav,.foot,.row,.btn,.bar,header,.topbar') && e.closest('p,li')) continue;   // a link inside a sentence is text, not a target
      if (Math.min(r.width, r.height) < 43.5 && out.targets.length < 10) out.targets.push(sel(e) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
    }
  }
  return out;
}"""
