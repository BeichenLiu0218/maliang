const CCA_ENGINE = (function () {
  const esc = s => String(s ?? '').replace(/[&<>"']/g, m => ({ '&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;' }[m]));

  function harvey(score, size = 17) {
    const s = Math.max(0, Math.min(4, Number(score) || 0));
    let p = '';
    if (s === 1) p = '<path d="M10,10 L10,2 A8,8 0 0,1 18,10 Z" fill="#1A356C"/>';
    else if (s === 2) p = '<path d="M10,10 L10,2 A8,8 0 0,1 10,18 Z" fill="#1A356C"/>';
    else if (s === 3) p = '<path d="M10,10 L10,2 A8,8 0 1,1 2,10 Z" fill="#1A356C"/>';
    else if (s === 4) p = '<circle cx="10" cy="10" r="8" fill="#1A356C"/>';
    return `<svg width="${size}" height="${size}" viewBox="0 0 20 20" style="vertical-align:middle;"><circle cx="10" cy="10" r="8" fill="#FFF" stroke="#1A356C" stroke-width="1.5"/>${p}</svg>`;
  }

  function gauge(score, color = '#1677FF') {
    const v = Math.max(0, Math.min(100, Number(score) || 0));
    const R = 30, C = 2 * Math.PI * R, off = C * (1 - v / 100);
    return `<svg viewBox="0 0 76 76">
      <circle cx="38" cy="38" r="${R}" fill="none" stroke="#E2E8F0" stroke-width="6.5"/>
      <circle cx="38" cy="38" r="${R}" fill="none" stroke="${color}" stroke-width="6.5" stroke-dasharray="${C.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}" transform="rotate(-90 38 38)"/>
      <text x="38" y="42" text-anchor="middle" font-size="18.5" font-weight="800" fill="#0A192F" font-family="ui-monospace,monospace">${v}</text>
      <text x="38" y="54" text-anchor="middle" font-size="8.5" fill="#64748B">/ 100</text>
    </svg>`;
  }

  function barV(c) {
    const items = c.items || []; if (!items.length) return '';
    const W = 540, H = 225, pL = 36, pR = 20, pT = 30, pB = 38;
    const maxV = Math.max(...items.map(d => Number(d.val) || 0), 10) * 1.18;
    const slot = (W - pL - pR) / items.length, bw = Math.min(44, slot * 0.56);
    const grid = [0.25, 0.5, 0.75, 1].map(r => `<line x1="${pL}" y1="${((H - pB) - r * (H - pT - pB)).toFixed(1)}" x2="${W - pR}" y2="${((H - pB) - r * (H - pT - pB)).toFixed(1)}" stroke="#E2E8F0"/>`).join('');
    return `<svg viewBox="0 0 ${W} ${H}">${grid}<line x1="${pL}" y1="${H - pB}" x2="${W - pR}" y2="${H - pB}" stroke="#94A3B8"/>
      ${items.map((d, i) => {
        const cx = pL + slot * (i + 0.5), h = ((Number(d.val) || 0) / maxV) * (H - pT - pB), y = (H - pB) - h;
        const col = d.highlight ? '#1677FF' : (d.color || c.color || '#1A356C');
        return `<rect x="${(cx - bw / 2).toFixed(1)}" y="${y.toFixed(1)}" width="${bw.toFixed(1)}" height="${h.toFixed(1)}" fill="${col}" rx="2"/>
          <text x="${cx.toFixed(1)}" y="${(y - 7).toFixed(1)}" text-anchor="middle" font-size="11" font-weight="800" fill="#0A192F" font-family="ui-monospace,monospace">${esc(d.val)}${esc(c.unit || '')}</text>
          <text x="${cx.toFixed(1)}" y="${H - 14}" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">${esc(d.label)}</text>`;
      }).join('')}</svg>`;
  }

  function barH(c) {
    const items = c.items || []; if (!items.length) return '';
    const W = 680, rH = 35, pL = 185, pR = 84, pT = 14, H = pT + items.length * rH + 12;
    const maxV = Math.max(...items.map(d => Number(d.val) || 0), 1) * 1.12;
    return `<svg viewBox="0 0 ${W} ${H}">${items.map((d, i) => {
      const y = pT + i * rH, bw = ((Number(d.val) || 0) / maxV) * (W - pL - pR);
      const col = d.highlight ? '#1677FF' : (d.color || c.color || '#1A356C');
      return `<text x="${pL - 10}" y="${y + 20}" text-anchor="end" font-size="11.6" font-weight="700" fill="#0A192F">${esc(d.label)}</text>
        <rect x="${pL}" y="${y + 6}" width="${W - pL - pR}" height="18" fill="#F1F5F9" rx="2"/>
        <rect x="${pL}" y="${y + 6}" width="${bw.toFixed(1)}" height="18" fill="${col}" rx="2"/>
        <text x="${(pL + bw + 8).toFixed(1)}" y="${y + 20}" font-size="11.4" font-weight="800" fill="${col}" font-family="ui-monospace,monospace">${esc(d.val_text || d.val)}</text>`;
    }).join('')}</svg>`;
  }

  function groupedBars(c) {
    const items = c.items || []; if (!items.length) return '';
    const W = 560, H = 225, pL = 34, pR = 20, pT = 36, pB = 36;
    const maxV = Math.max(...items.flatMap(d => [Number(d.a) || 0, Number(d.b) || 0]), 10) * 1.18;
    const slot = (W - pL - pR) / items.length, bw = Math.min(28, slot * 0.30);
    const ca = c.color_a || '#1A356C', cb = c.color_b || '#0D9488';
    return `<svg viewBox="0 0 ${W} ${H}">
      <rect x="${W - 265}" y="6" width="11" height="11" fill="${ca}" rx="2"/><text x="${W - 249}" y="15" font-size="11" font-weight="600" fill="#334155">${esc(c.label_a)}</text>
      <rect x="${W - 130}" y="6" width="11" height="11" fill="${cb}" rx="2"/><text x="${W - 114}" y="15" font-size="11" font-weight="600" fill="#334155">${esc(c.label_b)}</text>
      <line x1="${pL}" y1="${H - pB}" x2="${W - pR}" y2="${H - pB}" stroke="#94A3B8"/>
      ${items.map((d, i) => {
        const cx = pL + slot * (i + 0.5), ha = ((Number(d.a) || 0) / maxV) * (H - pT - pB), hb = ((Number(d.b) || 0) / maxV) * (H - pT - pB);
        return `<rect x="${(cx - bw - 2).toFixed(1)}" y="${(H - pB - ha).toFixed(1)}" width="${bw}" height="${ha.toFixed(1)}" fill="${ca}" rx="2"/>
          <text x="${(cx - bw / 2 - 2).toFixed(1)}" y="${(H - pB - ha - 5).toFixed(1)}" text-anchor="middle" font-size="10" font-weight="700" fill="${ca}" font-family="ui-monospace,monospace">${esc(d.a)}</text>
          <rect x="${(cx + 2).toFixed(1)}" y="${(H - pB - hb).toFixed(1)}" width="${bw}" height="${hb.toFixed(1)}" fill="${cb}" rx="2"/>
          <text x="${(cx + bw / 2 + 2).toFixed(1)}" y="${(H - pB - hb - 5).toFixed(1)}" text-anchor="middle" font-size="10" font-weight="700" fill="${cb}" font-family="ui-monospace,monospace">${esc(d.b)}</text>
          <text x="${cx.toFixed(1)}" y="${H - 13}" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">${esc(d.label)}</text>`;
      }).join('')}</svg>`;
  }

  function comboBarLine(c) {
    const items = c.items || []; if (!items.length) return '';
    const W = 720, H = 245, pL = 44, pR = 44, pT = 36, pB = 38;
    const maxBar = Math.max(...items.map(d => Number(d.bar) || 0), 10) * 1.22;
    const maxLine = Math.max(...items.map(d => Number(d.line) || 0), 5) * 1.25;
    const slot = (W - pL - pR) / items.length, bw = Math.min(36, slot * 0.48);
    const grid = [0.25, 0.5, 0.75, 1].map(r => `<line x1="${pL}" y1="${((H - pB) - r * (H - pT - pB)).toFixed(1)}" x2="${W - pR}" y2="${((H - pB) - r * (H - pT - pB)).toFixed(1)}" stroke="#E2E8F0"/>`).join('');
    let bars = '', pts = [];
    items.forEach((d, i) => {
      const cx = pL + slot * (i + 0.5);
      const bh = ((Number(d.bar) || 0) / maxBar) * (H - pT - pB);
      const by = (H - pB) - bh;
      const ly = (H - pB) - ((Number(d.line) || 0) / maxLine) * (H - pT - pB);
      pts.push({ x: cx, y: ly, v: d.line });
      bars += `<rect x="${(cx - bw / 2).toFixed(1)}" y="${by.toFixed(1)}" width="${bw.toFixed(1)}" height="${bh.toFixed(1)}" fill="#1677FF" fill-opacity="0.85" rx="2"/>
        <text x="${cx.toFixed(1)}" y="${(by - 5).toFixed(1)}" text-anchor="middle" font-size="10" font-weight="700" fill="#1A356C" font-family="ui-monospace,monospace">${esc(d.bar)}</text>
        <text x="${cx.toFixed(1)}" y="${H - 13}" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">${esc(d.label)}</text>`;
    });
    const lp = pts.map((p, i) => `${i ? 'L' : 'M'} ${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join(' ');
    const dots = pts.map(p => `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4.5" fill="#FFF" stroke="#0D9488" stroke-width="2.4"/>
      <text x="${p.x.toFixed(1)}" y="${(p.y - 9).toFixed(1)}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0D9488" font-family="ui-monospace,monospace">${esc(p.v)}起</text>`).join('');
    return `<svg viewBox="0 0 ${W} ${H}">
      <rect x="${pL}" y="8" width="12" height="12" fill="#1677FF" rx="2"/><text x="${pL + 17}" y="18" font-size="11" font-weight="700" fill="#334155">${esc(c.bar_label || '披露金额(亿元)')}</text>
      <circle cx="${pL + 155}" cy="14" r="4.5" fill="#FFF" stroke="#0D9488" stroke-width="2.2"/><text x="${pL + 165}" y="18" font-size="11" font-weight="700" fill="#0D9488">${esc(c.line_label || '融资事件数(起)')}</text>
      ${grid}<line x1="${pL}" y1="${H - pB}" x2="${W - pR}" y2="${H - pB}" stroke="#94A3B8"/>
      ${bars}<path d="${lp}" fill="none" stroke="#0D9488" stroke-width="2.6"/>${dots}</svg>`;
  }

  function areaTrend(c) {
    const s = c.series || []; if (!s.length) return '';
    const W = 520, H = 215, pL = 38, pR = 26, pT = 28, pB = 34;
    const maxV = Math.max(...s.map(x => Math.max(Number(x.val) || 0, Number(x.val2) || 0)), 10) * 1.18;
    const pts = s.map((x, i) => ({ x: pL + (i / Math.max(1, s.length - 1)) * (W - pL - pR), y: (H - pB) - ((Number(x.val) || 0) / maxV) * (H - pT - pB), ...x }));
    const lp = pts.map((p, i) => `${i ? 'L' : 'M'} ${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join(' ');
    const col = c.color || '#1677FF', gid = 'ag_' + Math.random().toString(36).slice(2, 7);
    let line2 = '';
    if (s.some(x => x.val2 !== undefined)) {
      const pts2 = s.map((x, i) => ({ x: pL + (i / Math.max(1, s.length - 1)) * (W - pL - pR), y: (H - pB) - ((Number(x.val2) || 0) / maxV) * (H - pT - pB), v: x.val2 }));
      const lp2 = pts2.map((p, i) => `${i ? 'L' : 'M'} ${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join(' ');
      line2 = `<path d="${lp2}" fill="none" stroke="#DC2626" stroke-width="2.2" stroke-dasharray="5 3"/>` +
        pts2.map(p => `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="3.8" fill="#FFF" stroke="#DC2626" stroke-width="2"/>
          <text x="${p.x.toFixed(1)}" y="${(p.y + 15).toFixed(1)}" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626" font-family="ui-monospace,monospace">${esc(p.v)}</text>`).join('');
    }
    const grid = [0.25, 0.5, 0.75, 1].map(r => `<line x1="${pL}" y1="${((H - pB) - r * (H - pT - pB)).toFixed(1)}" x2="${W - pR}" y2="${((H - pB) - r * (H - pT - pB)).toFixed(1)}" stroke="#E2E8F0"/>`).join('');
    return `<svg viewBox="0 0 ${W} ${H}"><defs><linearGradient id="${gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="${col}" stop-opacity="0.22"/><stop offset="100%" stop-color="${col}" stop-opacity="0.02"/></linearGradient></defs>
      ${grid}<line x1="${pL}" y1="${H - pB}" x2="${W - pR}" y2="${H - pB}" stroke="#94A3B8"/>
      <path d="${lp} L ${pts[pts.length - 1].x.toFixed(1)} ${H - pB} L ${pts[0].x.toFixed(1)} ${H - pB} Z" fill="url(#${gid})"/>
      <path d="${lp}" fill="none" stroke="${col}" stroke-width="2.6"/>${line2}
      ${pts.map(p => `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4.2" fill="#FFF" stroke="${col}" stroke-width="2.2"/>
        <text x="${p.x.toFixed(1)}" y="${(p.y - 9).toFixed(1)}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0A192F" font-family="ui-monospace,monospace">${esc(p.val)}${esc(c.unit || '')}</text>
        <text x="${p.x.toFixed(1)}" y="${H - 12}" text-anchor="middle" font-size="11" font-weight="600" fill="#64748B">${esc(p.label)}</text>`).join('')}</svg>`;
  }

  function donut(c) {
    const items = c.items || []; if (!items.length) return '';
    const W = 500, H = 225, cx = 122, cy = 112, R = 78, rIn = 46;
    const total = items.reduce((s, d) => s + (Number(d.val) || 0), 0) || 1;
    const palette = ['#1A356C', '#1677FF', '#0D9488', '#D97706', '#64748B', '#DC2626'];
    let ang = -Math.PI / 2, slices = '', leg = '';
    items.forEach((d, i) => {
      const v = Number(d.val) || 0, frac = v / total, a2 = ang + frac * 2 * Math.PI;
      const col = d.color || palette[i % palette.length];
      const large = frac > 0.5 ? 1 : 0;
      const x1 = cx + R * Math.cos(ang), y1 = cy + R * Math.sin(ang);
      const x2 = cx + R * Math.cos(a2), y2 = cy + R * Math.sin(a2);
      const ix1 = cx + rIn * Math.cos(a2), iy1 = cy + rIn * Math.sin(a2);
      const ix2 = cx + rIn * Math.cos(ang), iy2 = cy + rIn * Math.sin(ang);
      slices += `<path d="M ${x1.toFixed(1)} ${y1.toFixed(1)} A ${R} ${R} 0 ${large} 1 ${x2.toFixed(1)} ${y2.toFixed(1)} L ${ix1.toFixed(1)} ${iy1.toFixed(1)} A ${rIn} ${rIn} 0 ${large} 0 ${ix2.toFixed(1)} ${iy2.toFixed(1)} Z" fill="${col}" stroke="#FFF" stroke-width="1.8"/>`;
      const ly = 26 + i * 32;
      leg += `<rect x="236" y="${ly}" width="11" height="11" rx="2" fill="${col}"/>
        <text x="254" y="${ly + 10}" font-size="11.5" font-weight="700" fill="#0A192F">${esc(d.label)}</text>
        <text x="488" y="${ly + 10}" text-anchor="end" font-size="11.5" font-weight="800" fill="${col}" font-family="ui-monospace,monospace">${esc(d.val_text || (v + (c.unit || '')))} (${(frac * 100).toFixed(1)}%)</text>`;
      ang = a2;
    });
    return `<svg viewBox="0 0 ${W} ${H}">${slices}
      <text x="${cx}" y="${cy - 3}" text-anchor="middle" font-size="15" font-weight="800" fill="#0A192F" font-family="ui-monospace,monospace">${esc(c.center_val || total)}</text>
      <text x="${cx}" y="${cy + 14}" text-anchor="middle" font-size="10" fill="#64748B">${esc(c.center_sub || '样本总量')}</text>${leg}</svg>`;
  }

  function boxplot(c) {
    const items = c.items || []; if (!items.length) return '';
    const W = 680, H = 245, pL = 52, pR = 24, pT = 28, pB = 38;
    const maxV = Math.max(...items.map(d => Number(d.max) || 0), 10) * 1.15;
    const yP = v => (H - pB) - (v / maxV) * (H - pT - pB);
    const slot = (W - pL - pR) / items.length, bw = Math.min(44, slot * 0.42);
    const grid = [0.25, 0.5, 0.75, 1].map(r => {
      const val = maxV * r;
      return `<line x1="${pL}" y1="${yP(val).toFixed(1)}" x2="${W - pR}" y2="${yP(val).toFixed(1)}" stroke="#E2E8F0"/>
        <text x="${pL - 8}" y="${(yP(val) + 4).toFixed(1)}" text-anchor="end" font-size="10" fill="#64748B" font-family="ui-monospace,monospace">${val.toFixed(1)}</text>`;
    }).join('');
    const boxes = items.map((d, i) => {
      const cx = pL + slot * (i + 0.5);
      const yMin = yP(d.min), yQ1 = yP(d.q1), yMed = yP(d.med), yQ3 = yP(d.q3), yMax = yP(d.max);
      return `<line x1="${cx.toFixed(1)}" y1="${yMax.toFixed(1)}" x2="${cx.toFixed(1)}" y2="${yMin.toFixed(1)}" stroke="#1A356C" stroke-width="1.6"/>
        <line x1="${(cx - bw * 0.35).toFixed(1)}" y1="${yMax.toFixed(1)}" x2="${(cx + bw * 0.35).toFixed(1)}" y2="${yMax.toFixed(1)}" stroke="#1A356C" stroke-width="1.6"/>
        <line x1="${(cx - bw * 0.35).toFixed(1)}" y1="${yMin.toFixed(1)}" x2="${(cx + bw * 0.35).toFixed(1)}" y2="${yMin.toFixed(1)}" stroke="#1A356C" stroke-width="1.6"/>
        <rect x="${(cx - bw / 2).toFixed(1)}" y="${yQ3.toFixed(1)}" width="${bw}" height="${Math.max(4, yQ1 - yQ3).toFixed(1)}" fill="#EFF6FF" stroke="#1677FF" stroke-width="2" rx="2"/>
        <line x1="${(cx - bw / 2).toFixed(1)}" y1="${yMed.toFixed(1)}" x2="${(cx + bw / 2).toFixed(1)}" y2="${yMed.toFixed(1)}" stroke="#DC2626" stroke-width="2.5"/>
        <text x="${cx.toFixed(1)}" y="${(yMax - 6).toFixed(1)}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#475569" font-family="ui-monospace,monospace">Max:${d.max}</text>
        <text x="${(cx + bw / 2 + 5).toFixed(1)}" y="${(yMed + 3).toFixed(1)}" font-size="10" font-weight="800" fill="#DC2626" font-family="ui-monospace,monospace">中位:${d.med}</text>
        <text x="${cx.toFixed(1)}" y="${H - 13}" text-anchor="middle" font-size="11" font-weight="700" fill="#0A192F">${esc(d.label)}</text>`;
    }).join('');
    return `<svg viewBox="0 0 ${W} ${H}">${grid}<line x1="${pL}" y1="${H - pB}" x2="${W - pR}" y2="${H - pB}" stroke="#94A3B8"/>${boxes}
      <text x="${pL}" y="16" font-size="10.5" font-weight="700" fill="#64748B">单位：${esc(c.unit || '亿元人民币')}（箱体为 Q1–Q3 分位，红线为中位数）</text></svg>`;
  }

  function scatter(c) {
    const W = 680, H = 295, pL = 50, pR = 26, pT = 24, pB = 38;
    const midX = (pL + W - pR) / 2, midY = (pT + H - pB) / 2;
    const ql = c.q_labels || ['高估值·早期', '双高核心靶区', '低热观察区', '高性价比落地'];
    const cols = ['#1677FF', '#0D9488', '#D97706', '#1A356C', '#DC2626'];
    return `<svg viewBox="0 0 ${W} ${H}"><rect x="${pL}" y="${pT}" width="${W - pL - pR}" height="${H - pT - pB}" fill="#FFF" stroke="#CBD5E1"/>
      <rect x="${midX}" y="${pT}" width="${W - pR - midX}" height="${midY - pT}" fill="#EFF6FF" fill-opacity="0.68"/>
      <line x1="${midX}" y1="${pT}" x2="${midX}" y2="${H - pB}" stroke="#94A3B8" stroke-dasharray="4 3"/>
      <line x1="${pL}" y1="${midY}" x2="${W - pR}" y2="${midY}" stroke="#94A3B8" stroke-dasharray="4 3"/>
      <text x="${pL + 9}" y="${pT + 16}" font-size="10.5" font-weight="700" fill="#64748B">${esc(ql[0])}</text>
      <text x="${W - pR - 9}" y="${pT + 16}" text-anchor="end" font-size="10.5" font-weight="800" fill="#1677FF">${esc(ql[1])}</text>
      <text x="${pL + 9}" y="${H - pB - 9}" font-size="10.5" font-weight="700" fill="#94A3B8">${esc(ql[2])}</text>
      <text x="${W - pR - 9}" y="${H - pB - 9}" text-anchor="end" font-size="10.5" font-weight="700" fill="#0D9488">${esc(ql[3])}</text>
      <text x="${midX}" y="${H - 10}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155">${esc(c.x_label)} →</text>
      <text x="15" y="${midY}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#334155" transform="rotate(-90 15 ${midY})">${esc(c.y_label)} →</text>
      ${(c.points || []).map((pt, i) => {
        const px = pL + (Math.min(94, Math.max(6, Number(pt.x) || 50)) / 100) * (W - pL - pR);
        const py = (H - pB) - (Math.min(94, Math.max(6, Number(pt.y) || 50)) / 100) * (H - pT - pB);
        const r = Math.min(20, Math.max(7, Number(pt.r) || 11)), col = pt.color || cols[i % cols.length];
        return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="${r}" fill="${col}" fill-opacity="0.22" stroke="${col}" stroke-width="1.8"/>
          <circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="3.2" fill="${col}"/>
          <text x="${px.toFixed(1)}" y="${(py - r - 4).toFixed(1)}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0A192F">${esc(pt.name)}</text>`;
      }).join('')}</svg>`;
  }

  function radar(c) {
    const items = c.items || []; if (items.length < 3) return '';
    const cx = 185, cy = 135, R = 86, N = items.length;
    const pt = (i, r) => [cx + r * Math.cos(-Math.PI / 2 + i * 2 * Math.PI / N), cy + r * Math.sin(-Math.PI / 2 + i * 2 * Math.PI / N)];
    let grids = '', axes = '', lbls = '';
    [0.25, 0.5, 0.75, 1].forEach(f => { grids += `<polygon points="${items.map((_, i) => pt(i, R * f).map(v => v.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="#E2E8F0"/>`; });
    const ptsA = items.map((it, i) => {
      const [ax, ay] = pt(i, R); axes += `<line x1="${cx}" y1="${cy}" x2="${ax.toFixed(1)}" y2="${ay.toFixed(1)}" stroke="#E2E8F0"/>`;
      const [lx, ly] = pt(i, R + 20); const anc = Math.abs(lx - cx) < 8 ? 'middle' : (lx > cx ? 'start' : 'end');
      lbls += `<text x="${lx.toFixed(1)}" y="${(ly + 4).toFixed(1)}" text-anchor="${anc}" font-size="10.8" font-weight="700" fill="#334155">${esc(it.axis)} (${it.score})</text>`;
      return pt(i, R * Math.min(100, Math.max(0, Number(it.score) || 0)) / 100);
    });
    let polyB = '';
    if (items.some(it => it.score_b !== undefined)) {
      const ptsB = items.map((it, i) => pt(i, R * Math.min(100, Math.max(0, Number(it.score_b) || 0)) / 100));
      polyB = `<polygon points="${ptsB.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="rgba(13,148,136,0.14)" stroke="#0D9488" stroke-width="1.8" stroke-dasharray="4 3"/>`;
    }
    return `<svg viewBox="0 0 370 268">${grids}${axes}${polyB}
      <polygon points="${ptsA.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="rgba(22,119,255,0.2)" stroke="#1677FF" stroke-width="2.2"/>
      ${ptsA.map(p => `<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="3.6" fill="#1677FF" stroke="#FFF" stroke-width="1.5"/>`).join('')}${lbls}</svg>`;
  }

  function heatmap(c) {
    const rows = c.rows || [], cols = c.cols || [], mat = c.matrix || [];
    const lw = 175, cw = 96, ch = 35, th = 32, W = lw + cols.length * cw + 14, H = th + rows.length * ch + 10;
    const cf = v => v >= 85 ? ['#0F2958', '#FFF'] : v >= 70 ? ['#1677FF', '#FFF'] : v >= 50 ? ['#93C5FD', '#0A192F'] : ['#E2E8F0', '#475569'];
    return `<svg viewBox="0 0 ${W} ${H}">${cols.map((k, j) => `<text x="${lw + j * cw + cw / 2}" y="20" text-anchor="middle" font-size="11.2" font-weight="800" fill="#334155">${esc(k)}</text>`).join('')}
      ${rows.map((r, i) => {
        const y = th + i * ch;
        return `<text x="${lw - 10}" y="${y + 21}" text-anchor="end" font-size="11.2" font-weight="700" fill="#0A192F">${esc(r)}</text>` +
          cols.map((_, j) => {
            const v = Number(mat[i]?.[j] ?? 0), [bg, fg] = cf(v);
            return `<rect x="${lw + j * cw + 3}" y="${y + 3}" width="${cw - 6}" height="${ch - 6}" rx="3" fill="${bg}"/>
              <text x="${lw + j * cw + cw / 2}" y="${y + 21}" text-anchor="middle" font-size="11.2" font-weight="800" fill="${fg}" font-family="ui-monospace,monospace">${v}</text>`;
          }).join('');
      }).join('')}</svg>`;
  }

  function sankey(c) {
    // 3-column proportional ribbon Sankey diagram
    const cols = c.columns || [], flows = c.flows || [];
    if (!cols.length) return '';
    const W = 900, H = 310, nodeW = 148, pT = 34, pB = 18;
    const xPos = [24, (W - nodeW) / 2, W - nodeW - 24];
    const nodeCoords = {};
    let nodesSvg = '', ribbonsSvg = '';

    cols.forEach((col, ci) => {
      const x = xPos[ci], color = col.color || '#1A356C';
      nodesSvg += `<text x="${x + nodeW / 2}" y="19" text-anchor="middle" font-size="12" font-weight="800" fill="${color}">${esc(col.title)}</text>`;
      const items = col.items || [];
      const totalV = items.reduce((s, it) => s + (Number(it.val) || 10), 0);
      const availH = H - pT - pB - (items.length - 1) * 10;
      let curY = pT;
      items.forEach(it => {
        const h = Math.max(26, ((Number(it.val) || 10) / totalV) * availH);
        nodeCoords[it.id] = { x, w: nodeW, y: curY, h, outUsed: 0, inUsed: 0, total: Number(it.val) || 10 };
        nodesSvg += `<rect x="${x}" y="${curY.toFixed(1)}" width="${nodeW}" height="${h.toFixed(1)}" rx="3" fill="#FFF" stroke="${color}" stroke-width="1.4"/>
          <rect x="${x}" y="${curY.toFixed(1)}" width="4.5" height="${h.toFixed(1)}" fill="${color}"/>
          <text x="${x + 11}" y="${(curY + h / 2 - 2).toFixed(1)}" font-size="11.2" font-weight="700" fill="#0A192F">${esc(it.label)}</text>
          <text x="${x + 11}" y="${(curY + h / 2 + 11).toFixed(1)}" font-size="10" font-weight="700" fill="${color}" font-family="ui-monospace,monospace">${esc(it.val_text || it.val)}</text>`;
        curY += h + 10;
      });
    });

    flows.forEach(fl => {
      const a = nodeCoords[fl.from], b = nodeCoords[fl.to];
      if (!a || !b) return;
      const v = Number(fl.val) || 5;
      const ha = (v / a.total) * a.h, hb = (v / b.total) * b.h;
      const y1 = a.y + a.outUsed, y2 = b.y + b.inUsed;
      a.outUsed += ha; b.inUsed += hb;
      const x1 = a.x + a.w, x2 = b.x, mx = (x1 + x2) / 2;
      const col = fl.color || '#1677FF';
      ribbonsSvg += `<path d="M ${x1} ${y1.toFixed(1)} C ${mx} ${y1.toFixed(1)}, ${mx} ${y2.toFixed(1)}, ${x2} ${y2.toFixed(1)} L ${x2} ${(y2 + hb).toFixed(1)} C ${mx} ${(y2 + hb).toFixed(1)}, ${mx} ${(y1 + ha).toFixed(1)}, ${x1} ${(y1 + ha).toFixed(1)} Z" fill="${col}" fill-opacity="0.22"/>`;
    });

    return `<svg viewBox="0 0 ${W} ${H}">${ribbonsSvg}${nodesSvg}</svg>`;
  }

  function geoMap(c) {
    const W = 720, H = 270;
    const zones = [
      { n: '京津冀科研与国资高地', x: 355, y: 42, w: 145, h: 64 },
      { n: '长三角全链与市场化中心', x: 405, y: 120, w: 165, h: 72 },
      { n: '成渝先进制造与产业基金带', x: 215, y: 132, w: 165, h: 68 },
      { n: '粤港澳硬科技与跨境资本带', x: 345, y: 204, w: 175, h: 52 },
      { n: '海外战区（北美 / 欧洲 / 日韩）', x: 28, y: 55, w: 168, h: 160 }
    ];
    return `<svg viewBox="0 0 ${W} ${H}"><rect width="${W}" height="${H}" fill="#F8FAFC"/>
      ${zones.map(z => `<rect x="${z.x}" y="${z.y}" width="${z.w}" height="${z.h}" rx="6" fill="#E2E8F0" fill-opacity="0.58" stroke="#CBD5E1" stroke-dasharray="3 2"/>
        <text x="${z.x + 8}" y="${z.y + 15}" font-size="10" font-weight="700" fill="#64748B">${z.n}</text>`).join('')}
      ${(c.hubs || []).map(h => {
        const cx = (Number(h.x) || 50) / 100 * W, cy = (Number(h.y) || 50) / 100 * H, r = Math.max(9, Math.min(22, Number(h.r) || 14));
        const col = h.color || '#1677FF';
        return `<circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r}" fill="${col}" fill-opacity="0.24" stroke="${col}" stroke-width="1.8"/>
          <circle cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="3.4" fill="#0A192F"/>
          <text x="${cx.toFixed(1)}" y="${(cy - r - 4).toFixed(1)}" text-anchor="middle" font-size="10.6" font-weight="800" fill="#0A192F">${esc(h.name)}</text>`;
      }).join('')}</svg>`;
  }

  function funnel(c) {
    const stages = c.stages || []; if (!stages.length) return '';
    const W = 760, rH = 48, H = stages.length * rH + 16, cx = 220, maxW = 360;
    return `<svg viewBox="0 0 ${W} ${H}">${stages.map((st, i) => {
      const y = 8 + i * rH;
      const wTop = maxW * (st.width / 100);
      const wBot = maxW * (((stages[i + 1]?.width ?? (st.width - 14)) + st.width) / 200);
      const pts = `${(cx - wTop / 2).toFixed(1)},${y} ${(cx + wTop / 2).toFixed(1)},${y} ${(cx + wBot / 2).toFixed(1)},${y + rH - 7} ${(cx - wBot / 2).toFixed(1)},${y + rH - 7}`;
      return `<polygon points="${pts}" fill="${st.color || '#1A356C'}" fill-opacity="0.92"/>
        <text x="${cx}" y="${y + 19}" text-anchor="middle" font-size="12" font-weight="800" fill="#FFF">${esc(st.count)}</text>
        <text x="${cx}" y="${y + 34}" text-anchor="middle" font-size="10" fill="#DBEAFE">${esc(st.label)}</text>
        <line x1="${(cx + wTop / 2 + 6).toFixed(1)}" y1="${y + 21}" x2="418" y2="${y + 21}" stroke="#CBD5E1" stroke-dasharray="3 2"/>
        <rect x="422" y="${y + 4}" width="322" height="33" rx="3" fill="#FFF" stroke="#CBD5E1"/>
        <text x="432" y="${y + 24}" font-size="11.2" font-weight="600" fill="#1E293B">${esc(st.note)}</text>`;
    }).join('')}</svg>`;
  }

  function network(c) {
    const layers = c.layers || []; if (!layers.length) return '';
    const W = 900, nC = layers.length, colW = Math.min(220, Math.floor((W - (nC - 1) * 44) / nC));
    const gap = (W - nC * colW) / Math.max(1, nC - 1);
    const maxN = Math.max(...layers.map(l => (l.nodes || []).length), 1), H = Math.max(230, maxN * 62 + 52);
    let coords = {}, nSvg = '', lSvg = '';
    layers.forEach((lay, ci) => {
      const x = ci * (colW + gap), col = lay.color || '#1A356C';
      nSvg += `<text x="${(x + colW / 2).toFixed(1)}" y="19" text-anchor="middle" font-size="12" font-weight="800" fill="${col}">${esc(lay.title)}</text>`;
      const ns = lay.nodes || [], step = (H - 46) / Math.max(1, ns.length);
      ns.forEach((n, ni) => {
        const y = 32 + ni * step + (step - 45) / 2;
        coords[n.id] = { lx: x, rx: x + colW, cy: y + 22.5 };
        nSvg += `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)})"><rect width="${colW}" height="45" rx="4" fill="#FFF" stroke="${col}" stroke-width="1.3"/>
          <rect width="4" height="45" rx="1" fill="${col}"/>
          <text x="11" y="18" font-size="11.4" font-weight="700" fill="#0A192F">${esc(n.label)}</text>
          <text x="11" y="34" font-size="9.8" fill="#64748B">${esc(n.sub || '')}</text></g>`;
      });
    });
    layers.forEach(lay => (lay.nodes || []).forEach(n => (n.to || []).forEach(tid => {
      const a = coords[n.id], b = coords[tid];
      if (a && b) { const mx = (a.rx + b.lx) / 2; lSvg += `<path d="M ${a.rx} ${a.cy} C ${mx} ${a.cy}, ${mx} ${b.cy}, ${b.lx} ${b.cy}" fill="none" stroke="#94A3B8" stroke-width="1.5" stroke-opacity="0.78"/>`; }
    })));
    return `<svg viewBox="0 0 ${W} ${H}">${lSvg}${nSvg}</svg>`;
  }

  function gantt(c) {
    const tasks = c.tasks || [], cols = c.cols || ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7'];
    const W = 780, rH = 38, lw = 225, th = 28, H = th + tasks.length * rH + 10, cw = (W - lw - 14) / cols.length;
    return `<svg viewBox="0 0 ${W} ${H}">${cols.map((k, i) => `<line x1="${(lw + i * cw).toFixed(1)}" y1="${th}" x2="${(lw + i * cw).toFixed(1)}" y2="${H - 6}" stroke="#E2E8F0"/>
      <text x="${(lw + (i + 0.5) * cw).toFixed(1)}" y="18" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">${esc(k)}</text>`).join('')}
      ${tasks.map((t, i) => {
        const y = th + i * rH, x = lw + ((Number(t.start) || 1) - 1) * cw, bw = Math.max(0.8, Number(t.dur) || 2) * cw;
        return `<text x="${lw - 10}" y="${y + 22}" text-anchor="end" font-size="11.4" font-weight="700" fill="#0A192F">${esc(t.name)}</text>
          <rect x="${x.toFixed(1)}" y="${y + 7}" width="${bw.toFixed(1)}" height="21" rx="3" fill="${t.color || '#1677FF'}"/>
          <text x="${(x + bw / 2).toFixed(1)}" y="${y + 21}" text-anchor="middle" font-size="10" font-weight="700" fill="#FFF">${esc(t.tag || '')}</text>`;
      }).join('')}</svg>`;
  }

  function renderChart(ch) {
    const map = {
      bar_v: barV, bar_h: barH, grouped_bars: groupedBars, combo: comboBarLine,
      area: areaTrend, donut, boxplot, scatter, radar, heatmap, sankey,
      geo_map: geoMap, funnel, network, gantt
    };
    const svg = map[ch.type] ? map[ch.type](ch) : '';
    const cap = (ch.cap_l || ch.cap_r) ? `<div class="fig-cap"><span>${esc(ch.cap_l || '')}</span><strong>${esc(ch.cap_r || '')}</strong></div>` : '';
    return `<figure class="figure-box"><div class="fig-head"><span class="fig-title">${esc(ch.title)}</span><span class="fig-tag">${esc(ch.tag || '')}</span></div><div class="fig-canvas">${svg}</div>${cap}</figure>`;
  }

  function renderTable(tbl, idx) {
    const uid = 'tbl_' + idx;
    const cols = tbl.columns || [], rows = tbl.rows || [];
    let filterBar = '';
    if (tbl.filter_key) {
      const cats = ['全部', ...Array.from(new Set(rows.map(r => r[tbl.filter_key]).filter(Boolean)))];
      filterBar = `<div class="filter-bar" data-ft="${uid}">
        <input class="search-input" type="text" placeholder="输入关键词实时筛选任意列..." />
        ${cats.map((c, i) => `<button type="button" class="filter-btn ${i === 0 ? 'active' : ''}" data-cat="${esc(c)}">${esc(c)}</button>`).join('')}
        <button type="button" class="btn-csv" data-csv="${uid}">导出 CSV</button></div>`;
    }
    const ths = cols.map(c => `<th class="${c.center ? 'center' : ''}">${esc(c.label)}</th>`).join('');
    const trs = rows.map(r => {
      const fv = tbl.filter_key ? `data-fval="${esc(r[tbl.filter_key] || '')}"` : '';
      const txt = `data-text="${esc(Object.values(r).join(' ').toLowerCase())}"`;
      const tds = cols.map(c => {
        const v = r[c.key];
        if (c.kind === 'harvey') return `<td class="center">${harvey(v)}</td>`;
        if (c.kind === 'pill') return `<td><span class="pill ${esc(r[c.key + '_tone'] || 'pill-blue')}">${esc(v)}</span></td>`;
        if (c.kind === 'mono') return `<td class="mono">${esc(v)}</td>`;
        if (c.kind === 'bar') {
          const pct = Math.max(4, Math.min(100, Number(v) || 0));
          return `<td><div class="ibar"><div class="ibar-t"><div class="ibar-f ${esc(r[c.key + '_tone'] || '')}" style="width:${pct}%"></div></div><span class="mono">${pct}%</span></div></td>`;
        }
        return `<td>${esc(v)}</td>`;
      }).join('');
      return `<tr class="${r._hl ? 'hl-row' : ''}" ${fv} ${txt}>${tds}</tr>`;
    }).join('');
    const note = tbl.note ? `<div class="table-note">${esc(tbl.note)}</div>` : '';
    return `<div class="table-block"><div class="table-title">${esc(tbl.title)}</div>${filterBar}
      <div class="table-scroll"><table class="data-table" id="${uid}"><thead><tr>${ths}</tr></thead><tbody>${trs}</tbody></table></div>${note}</div>`;
  }

  function renderPage(data) {
    const m = data.meta || {}, h = data.hero || {};
    document.getElementById('sb-kicker').textContent = `${m.code} · CAPITAL CHAIN AGENT`;
    document.getElementById('sb-title').textContent = m.short_title || m.name;
    document.getElementById('sb-sub').textContent = `关联技能：${m.skills || '-'}`;
    document.getElementById('eyebrow').innerHTML = `<span class="doc-badge">${esc(m.code)} · ${esc(m.stage)}</span>` +
      (h.tags || []).map(t => `<span class="role-badge">${esc(t)}</span>`).join('') +
      `<span class="wf-badge">${esc(m.workflow || 'CCA')}</span>`;
    document.getElementById('h1-title').textContent = h.title || m.name;
    document.getElementById('en-sub').textContent = h.en_title || '';
    document.getElementById('lead-desc').textContent = h.subtitle || '';
    document.getElementById('meta-chips').innerHTML = (h.chips || []).map(c => `<span class="meta-chip">${esc(c)}</span>`).join('');
    document.getElementById('gauge-wrap').innerHTML = gauge(h.score ?? 90, h.score_color || '#1677FF');
    document.getElementById('mosaic-k').textContent = h.score_label || 'CAPITAL ANALYTICS';
    document.getElementById('mosaic-v').textContent = h.grade || '-';
    document.getElementById('mosaic-s').textContent = h.grade_sub || '';

    document.getElementById('tele-strip').innerHTML = (data.telemetry || []).map(t => `
      <div class="tele-cell"><div class="tele-k">${esc(t.label)}</div>
        <div class="tele-v">${esc(t.value)}</div>
        <div class="tele-d ${esc(t.tone || '')}">${esc(t.delta || '')}</div>
        <div class="tele-s">${esc(t.sub || '')}</div></div>`).join('');

    let toc = [], chHtml = [], tblIdx = 0;
    (data.chapters || []).forEach((ch, ci) => {
      const cid = 'ch_' + (ci + 1);
      toc.push(`<a href="#${cid}" class="toc-ch ${ci === 0 ? 'active' : ''}">${String(ci + 1).padStart(2, '0')} · ${esc(ch.short_title || ch.title)}</a>`);
      const blocksHtml = (ch.blocks || []).map((b, bi) => {
        const bid = `${cid}_b${bi + 1}`;
        if (b.sub_title) toc.push(`<a href="#${bid}" class="toc-sub">${esc(b.sub_title)}</a>`);
        let inner = b.sub_title ? `<h3 class="sub-h">${esc(b.sub_title)}</h3>` : '';
        if (b.callout) inner += `<div class="callout ${esc(b.callout_tone || '')}"><div class="callout-k">${esc(b.callout_k || '核心研判')}</div><div>${esc(b.callout)}</div></div>`;
        if (b.paragraphs) inner += b.paragraphs.map(p => `<p class="prose-p">${esc(p)}</p>`).join('');
        if (b.charts && b.charts.length === 2 && b.side_by_side) {
          inner += `<div class="chart-grid-2">${b.charts.map(renderChart).join('')}</div>`;
        } else if (b.charts) {
          inner += b.charts.map(renderChart).join('');
        }
        if (b.cards) {
          const cls = b.cols === 4 ? 'cards-4' : b.cols === 3 ? 'cards-3' : 'cards-2';
          inner += `<div class="${cls}">${b.cards.map(it => `<div class="card-item ${esc(it.tone || '')}">
            <div class="ci-top"><span class="ci-title">${esc(it.title)}</span>${it.badge ? `<span class="pill ${esc(it.badge_tone || 'pill-blue')}">${esc(it.badge)}</span>` : ''}</div>
            <div class="ci-desc">${esc(it.desc)}</div></div>`).join('')}</div>`;
        }
        if (b.timeline) {
          inner += `<div class="timeline">${b.timeline.map(it => `<div class="tl-item ${it.risk ? 'risk' : (it.hot ? 'hot' : '')}">
            <div class="ci-top"><span class="mono">${esc(it.date)}</span><span class="pill ${esc(it.tone || 'pill-blue')}">${esc(it.tag || '')}</span></div>
            <div class="ci-title" style="margin:3px 0;">${esc(it.title)}</div><div class="ci-desc">${esc(it.desc)}</div></div>`).join('')}</div>`;
        }
        if (b.tables) inner += b.tables.map(t => renderTable(t, ++tblIdx)).join('');
        return `<div class="sub-block" id="${bid}">${inner}</div>`;
      }).join('');

      chHtml.push(`<section class="chapter" id="${cid}">
        <div class="ch-head ${ch.is_risk ? 'risk-head' : ''}">
          <div><div class="ch-num">SECTION ${String(ci + 1).padStart(2, '0')}</div><h2 class="ch-title">${esc(ch.title)}</h2></div>
          <span class="ch-kicker">${esc(ch.kicker || '')}</span>
        </div>
        ${ch.lead ? `<p class="ch-lead">${esc(ch.lead)}</p>` : ''}
        ${blocksHtml}
      </section>`);
    });

    document.getElementById('toc-nav').innerHTML = toc.join('');
    document.getElementById('chapters-root').innerHTML = chHtml.join('');
    document.getElementById('footer-meta').textContent = `${m.code}｜${m.name} ｜ 统计口径：${m.currency_basis || 'CNY/USD分列核验'}`;

    // Bind filter bars & CSV export
    document.querySelectorAll('.filter-bar').forEach(bar => {
      const uid = bar.dataset.ft, tbl = document.getElementById(uid), inp = bar.querySelector('input');
      let cur = '全部';
      const apply = () => {
        const q = (inp.value || '').trim().toLowerCase();
        tbl.querySelectorAll('tbody tr').forEach(tr => {
          const okC = (cur === '全部') || (tr.dataset.fval === cur);
          const okQ = !q || (tr.dataset.text || '').includes(q);
          tr.style.display = (okC && okQ) ? '' : 'none';
        });
      };
      inp.addEventListener('input', apply);
      bar.querySelectorAll('.filter-btn').forEach(btn => btn.addEventListener('click', () => {
        bar.querySelectorAll('.filter-btn').forEach(x => x.classList.remove('active'));
        btn.classList.add('active'); cur = btn.dataset.cat; apply();
      }));
      const csvBtn = bar.querySelector('.btn-csv');
      if (csvBtn) csvBtn.addEventListener('click', () => {
        const lines = [Array.from(tbl.querySelectorAll('thead th')).map(th => `"${th.innerText.replace(/"/g, '""')}"`).join(',')];
        tbl.querySelectorAll('tbody tr').forEach(tr => {
          if (tr.style.display === 'none') return;
          lines.push(Array.from(tr.querySelectorAll('td')).map(td => `"${td.innerText.replace(/\s+/g, ' ').trim().replace(/"/g, '""')}"`).join(','));
        });
        const blob = new Blob(['\uFEFF' + lines.join('\n')], { type: 'text/csv;charset=utf-8;' });
        const u = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = u; a.download = `${m.code}_${uid}.csv`; a.click(); URL.revokeObjectURL(u);
      });
    });

    document.getElementById('btn-json').addEventListener('click', () => {
      const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json;charset=utf-8' });
      const u = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = u; a.download = `${m.code}_${m.name}.json`; a.click(); URL.revokeObjectURL(u);
    });

    // Scroll spy
    const links = Array.from(document.querySelectorAll('#toc-nav a'));
    const targets = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
    window.addEventListener('scroll', () => {
      let idx = 0; const y = window.scrollY + 110;
      targets.forEach((el, i) => { if (el.offsetTop <= y) idx = i; });
      links.forEach((l, i) => l.classList.toggle('active', i === idx));
    }, { passive: true });
  }

  return { renderPage, gauge, esc };
})();