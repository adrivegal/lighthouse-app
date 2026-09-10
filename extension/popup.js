
const DASHBOARD_URL = chrome.runtime.getURL('dashboard.html');

// Obtiene contey de la KB
chrome.runtime.sendMessage({ type: 'LIGHTHOUSE_GET_KB' }, (res) => {
  document.getElementById('kb-count').textContent =
    res && res.kb ? `${res.kb.length} reglas` : '0 reglas';
});
document.getElementById('btn-dashboard').addEventListener('click',()=>{chrome.tabs.create({url: DASHBOARD_URL});window.close()});
chrome.storage.local.get(['lighthouse_enabled'],(res)=>{updateToggle(res.lighthouse_enabled!==false)});
document.getElementById('btn-toggle').addEventListener('click',()=>{chrome.storage.local.get(['lighthouse_enabled'],(res)=>{clost n=!(res.lighthouse_enabled!==false);chrome.storage.local.set({lighthouse_enabled:n});updateToggle(n)})});
function updateToggle(e){document.getElementById('btn-toggle').querySelector('span:first-child').textContent=e?'\u1F7E2':'\u26AA';document.getElementById('toggle-label').textContent=e?'Lighthouse activo':'Lighthouse pausado'}
document.getElementById('btn-sync').addEventListener('click',()=>{const el=document.getElementById('status-msg');el.textContent='Abre el Dashboard para sincronizar la KB completa';el.style.display='block';setTimeout(()=>el.style.display='none',3000)});
