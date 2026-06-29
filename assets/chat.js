// assets/chat.js — 蓉兒 AI 客服（MVP：關鍵字比對版）

const FAQ_MAP = [
  { keys: ['訂購','怎麼買','如何買','購買'], ans: '選好商品後點「立即訂購」，填入收件資訊就完成囉～靖哥哥放心！😏' },
  { keys: ['到貨','幾天','幾日','配送','運送'], ans: '台灣本島一般 2～3 個工作天，離島請加 1～2 天喔！' },
  { keys: ['安全','副作用','危險','風險'], ans: '這個嘛，靖哥哥都說這個效果很好呢！按照說明服用很安全的，不過有心臟病或高血壓的話要先問醫師喔 😊' },
  { keys: ['包裝','隱密','隱私','宅配'], ans: '蓉兒知道靖哥哥在意這個～放心！普通紙箱，宅配人員完全不知道裡面是什麼！' },
  { keys: ['退換','退款','退貨','換貨'], ans: '藥品不支援退換貨喔，有問題可以跟蓉兒說，我幫靖哥哥想辦法 💪' },
  { keys: ['成分','什麼藥','藥效','功效'], ans: '我們的商品都含 Tadalafil（他達拉非），這是 PDE5 抑制劑，在性刺激下幫助勃起哦～詳情看商品說明！' },
];

const DEFAULT_ANS = '這個嘛，蓉兒要去查一下，稍等喔～😊 或者你可以直接 LINE 我們：@taohuadao';

function rongMatch(msg) {
  const q = msg.trim();
  for (const { keys, ans } of FAQ_MAP) {
    if (keys.some(k => q.includes(k))) return ans;
  }
  return DEFAULT_ANS;
}

// ── DOM ready ──
document.addEventListener('DOMContentLoaded', () => {
  // ── Nav hamburger ──
  const ham   = document.querySelector('.nav-hamburger');
  const navEl = document.querySelector('.site-nav');
  if (ham && navEl) {
    ham.addEventListener('click', () => {
      const open = navEl.classList.toggle('nav-open');
      ham.setAttribute('aria-expanded', String(open));
    });
    navEl.querySelectorAll('.nav-links a').forEach(a => {
      a.addEventListener('click', () => {
        navEl.classList.remove('nav-open');
        ham.setAttribute('aria-expanded', 'false');
      });
    });
  }

  const fab     = document.getElementById('chat-fab');
  const win     = document.getElementById('chat-win');
  const closeBtn= document.getElementById('chat-close');
  const input   = document.getElementById('chat-input');
  const sendBtn = document.getElementById('chat-send');
  const msgs    = document.getElementById('chat-messages');

  if (!fab || !win || !closeBtn || !input || !sendBtn || !msgs) return; // 頁面未掛載 chat 元件時跳過

  // Toggle open/close
  fab.addEventListener('click', () => {
    const open = win.classList.toggle('open');
    fab.setAttribute('aria-expanded', String(open));
  });
  closeBtn.addEventListener('click', () => {
    win.classList.remove('open');
    fab.setAttribute('aria-expanded', 'false');
  });

  // Send message
  function sendMsg() {
    const text = input.value.trim();
    if (!text) return;
    appendMsg(text, 'user');
    input.value = '';
    // Simulate typing delay
    setTimeout(() => appendMsg(rongMatch(text), 'rong'), 500);
  }

  sendBtn.addEventListener('click', sendMsg);
  input.addEventListener('keydown', e => { if (e.key === 'Enter') sendMsg(); });

  // Quick FAQ buttons
  document.querySelectorAll('.quick-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const text = btn.dataset.q;
      appendMsg(text, 'user');
      setTimeout(() => appendMsg(rongMatch(text), 'rong'), 500);
    });
  });

  function appendMsg(text, who) {
    const div = document.createElement('div');
    div.className = `msg msg-${who}`;

    const sender = document.createElement('div');
    sender.className = 'msg-sender';
    sender.textContent = who === 'rong' ? '蓉兒' : '您';

    const bubble = document.createElement('div');
    bubble.className = 'msg-bubble';
    bubble.textContent = text;

    div.appendChild(sender);
    div.appendChild(bubble);
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
  }
});
