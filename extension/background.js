// Lighthouse - background.js
const KB_STORAGE_KEY = 'lighthouse_kb';
const KB_VERSION_KEY = 'lighthouse_kb_version';

chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.type === 'LIGHTHOUSE_QUERY') { handleQuery(msg.payload).then(sendResponse); return true; }
  if (msg.type === 'LIGHTHOUSE_SYNC_KB') { syncKB(msg.payload).then(sendResponse); return true; }
  if (msg.type === 'LIGHTHOUSE_GET_KB') {
    chrome.storage.local.get([KB_STORAGE_KEY, KB_VERSION_KEY], (result) => {
      sendResponse({ kb: result[KB_STORAGE_KEY] || [], version: result[KB_VERSION_KEY] || null });
    }); return true;
  }
});

async function handleQuery({ asin, title, keywords }) {
  return new Promise((resolve) => {
    chrome.storage.local.get([KB_STORAGE_KEY], (result) => {
      const kb = result[KB_STORAGE_KEY] || [];
      resolve({ matches: searchKB(kb, { asin, title, keywords }) });
    });
  });
}

function searchKB(kb, { asin, title, keywords }) {
  const res = [], st = [asin, title, ...(keywords||[])].join(' ').toLowerCase();
  for (const e of kb) {
    let s = 0;
    const t = [e.subject, e.summary, e.full_text, e.asins, e.applies_to].join(' ').toLowerCase();
    if (asin && (e.asins||'').toLowerCase().includes(asin.toLowerCase())) s += 100;
    for (const w of st.split(/\s+/).filter(w => w.length > 3)) if (t.includes(w)) s += 5;
    if (s >= 10) res.push({...e, _score: s});
  }
  res.sort((a, b) => b._score - a._score);
  return res.slice(0, 3);
}

async function syncKB(records) {
  return new Promise(r => {
    chrome.storage.local.set(
      { [KB_STORAGE_KEY]: records, [KB_VERSION_KEY]: new Date().toISOString() },
      () => r({ ok: true, count: records.length })
    );
  });
}
