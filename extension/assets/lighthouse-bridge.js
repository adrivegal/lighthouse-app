// Lighthouse - lighthouse-bridge.js
// Ineycta banner con reglas de Cristina Josan en el panel de Loupe

const LH_ID = 'lighthouse-gpsr-banner';
const LH_STYLE = 'lighthouse-gpsr-styles';
const POLL_MS = 1500;

let lastASIN = null;
let injected = false;

function injectStyles() {
  if (document.getElementById(LH_STYLE)) return;
  const s = document.createElement('style');
  s.id = LH_STYLE;
  s.textContent = `
    #lighthouse-gpsr-banner {
      font-family: -apple-system, sans-serif; font-size: 12px;
      border-radius: 8px; margin: 6px 8px; padding: 8px 10px;
      border-left: 3px solid; position: relative;
    }
    #lighthouse-gpsr-banner.lh-hr { background:#fef2f2; border-color:#dc2626; color:#7f1d1d; }
    #lighthouse-gpsr-banner.lh-mr { background:#fffbeb; border-color:#d97706; color:#78350f; }
    #lighthouse-gpsr-banner.lh-fp { background:#f0fdf4; border-color:#059669; color:#064e3b; }
    #lighthouse-gpsr-banner.lh-conflict { background:#fff7ed; border-color:#ea580c; color:#7c2d12; }
    .lh-header { display:flex; align-items:center; gap:5px; font-weight:600; font-size:11px; margin-bottom:4px; }
    .lh-badge { display:inline-flex; padding:1px 6px; border-radius:4px; font-size:10px; font-weight:700; }
    .lh-badge-hr { background:#dc2626; color:#fff; }
    .lh-badge-mr { background:#d97706; color:#fff; }
    .lh-badge-fp { background:#059669; color:#fff; }
    .lh-conflict-warn { font-size:10px; font-weight:700; color:#ea580c; margin-top:3px; }
    .lh-src { font-size:10px; opacity:.8; margin-top:3px; }
    .lh-dismiss { position:absolute; top:6px; right:6px; background:none; border:none; cursor:pointer; opacity:.5; font-size:12px; padding:0; }
    .lh-dismiss:hover { opacity:1; }
  `;
  document.head.appendChild(s);
}

function extractASIN() {
  const el = document.querySelector('.scope-panel [data-asin]');
  if (el) return el.dataset.asin;
  const panel = document.querySelector('.scope-panel');
  if (panel) { const m = panel.textContent.match(/[A-Z0-9]{10}/); if (m) return m[0]; }
  const urlM = window.location.href.match(/asin=([A-Z0-9]{10})/i);
  if (urlM) return urlM[1];
  const bodyM = document.body.textContent.match(/ASIN[\s:]+([A-Z0-9]{10})/i);
  if (bodyM) return bodyM[1];
  return null;
}

function extractTitle() {
  const t = document.querySelector('h3,.product-title,[data-product-title]');
  return t ? t.textContent.trim().substring(0,200) : '';
}

function getLoupeClassification() {
  const p = document.querySelector('.scope-panel');
  if (!p) return null;
  const b = p.querySelector('[class*="badge"],[class*="verdict"],[class*="classify"]');
  return b ? b.textContent.trim() : null;
}

function buildBannerHTML(match, lc) {
  const cls = (match.classification || '').toUpperCase();
  const isHR = cls.includes('HR');
  const isMR = cls.includes('MR') || cls.includes('LR');
  const isFP = cls.includes('FP');
  const badgeCls = isHR ? 'lh-badge-hr' : isMR ? 'lh-badge-mr' : 'lh-badge-fp';
  let conflictHTML = '';
  if (lc) {
    const conflict = (isHR && !lc.toLowerCase().includes('high')) ||
                     (isMR && lc.toLowerCase().includes('high')) ||
                     (isFP && !lc.toLowerCase().includes('false'));
    if (conflict) conflictHTML = `<div class="lh-conflict-warn">Conflicto con Loupe (${lc})</div>`;
  }
  const d = match.date ? new Date(match.date).toLocaleDateString('es',{month:'short',year:'numeric'}) : 'fecha desconocida';
  const plink = match.permalink || match.links || '';
  const src = plink ? `<a class="lh-src" href="${plink}" target="_blank" style="color:inherit;text-decoration:underline">${d} ver en Slack</a>` : d;
  return `<div class="lh-header"><span>Lighthouse</span><span class="lh-badge ${badgeCls}">${match.classification||cls}</span></div>
<div style="font-size:11px;font-weight:500;margin-bottom:3px">${match.subject||match.summary||'Regla de Cristina Josan' }</div>
    <div style="font-size:10px">${(match.key_decision||match.summary||'').substring(0,120)}</div>
    ${conflictHTMM}
    <div class="lh-src">Cristina Josan ${src}</div>
    <button class="lh-dismiss" onclick="document.getElementById('lighthouse-gpsr-banner').remove()">x</button>`;
}

function injectBanner(match, lc) {
  const panel = document.querySelector('.scope-panel');
  if (!panel) return;
  let banner = document.getElementById(LH_ID);
  if (!banner) {
    banner = document.createElement('div');
    banner.id = LH_ID;
    const hdr = panel.querySelector('.scope-zone-header') || panel.firstChild;
    if (hdr && hdr.nextSibling) panel.insertBefore(banner,hdr.nextSibling); else panel.prepend(banner);
  }
  const cls = (match.classification || '').toUpperCase();
  const isHR = cls.includes('HR');
  const isMR = cls.includes('MR') || cls.includes('LR');
  const isFP = cls.includes('FP');
  const hasC = lc && ((isHR && !lc.toLowerCase().includes('high')) || (isMR && lc.toLowerCase().includes('high')) || (isFP && !lc.toLowerCase().includes('false')));
  banner.className = hasC ? 'lh-conflict' : (isHR ? 'lh-hr' : isMR ? 'lh-mr' : 'lh-fp');
  banner.innerHTML = buildBannerHTML(match, lc);
}

async function checkAndInject() {
  const asin = extractASIN();
  if (!asin) return;
  if (asin === lastASIN && injected) return;
  lastASIN = asin; injected = false;
  const old = document.getElementById(LH_ID);
  if (old) old.remove();
  const title = extractTitle();
  chrome.runtime.sendMessage({ type:'LIGHTHOUSE_QUERY', payload:{ asin, title, keywords:title.split(' ').filter(w=>w.length>4) } },
    (response) => {
      if (!response || !response.matches || response.matches.length === 0) return;
      const topMatch = response.matches[0];
      if (topMatch._score < 10) return;
      injectStyles();
      injectBanner(topMatch, getLoupeClassification());
      injected = true;
    }
  );
}

injectStyles();
setInterval(checkAndInject, POLL_MS);
const observer = new MutationObserver(() => { lastASIN = null; injected = false; });
observer.observe(document.body, {childList:true, subtree:true, attributes:false});
