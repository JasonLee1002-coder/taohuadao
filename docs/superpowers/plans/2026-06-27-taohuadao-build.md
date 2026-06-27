# 桃花島網站 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 建置桃花島水墨電商網站，含首頁、4 個商品詳情頁、蓉兒 AI 客服浮窗，部署到 Vercel。

**Architecture:** 純 HTML + CSS + JS，無 framework。共用樣式與邏輯抽到 `assets/style.css` 和 `assets/chat.js`，各頁面直接 `<link>` / `<script>` 引入。商品圖直連 cialispros CDN，不下載到本地。

**Tech Stack:** 純 HTML5 / CSS3 / Vanilla JS · Google Fonts（Noto Serif TC, Noto Sans TC, EB Garamond）· Vercel 靜態部署

---

## 檔案結構

```
WEB_taohuadao/
├── index.html                        # 首頁
├── goods/
│   ├── extra-super-tadarise.html     # P4 超級犀利士雙效（模板原型）
│   ├── cialis-4.html                 # P1 犀利士 4粒
│   ├── cialis-30.html                # P2 犀利士 30粒
│   └── tadarise-5.html               # P3 每日錠
├── assets/
│   ├── style.css                     # 全站共用樣式（色盤、字型、Nav、Footer、卡片）
│   └── chat.js                       # 蓉兒浮窗邏輯（FAB toggle、FAQ 關鍵字比對）
└── docs/
    └── superpowers/
        ├── specs/2026-06-27-taohuadao-design.md
        └── plans/2026-06-27-taohuadao-build.md
```

---

## Task 1: 建立共用樣式 assets/style.css

**Files:**
- Create: `assets/style.css`

- [ ] **Step 1: 建立 assets/ 目錄並寫入 style.css**

```css
/* =============================================
   桃花島 — 全站共用樣式
   色盤: 深墨 #1A1209 | 桃紅 #E8547A | 金 #C9A84C | 翠綠 #4A9B6F | 靛藍 #2B4B7E
   ============================================= */

@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@700;900&family=Noto+Sans+TC:wght@400;600&family=EB+Garamond&display=swap');

/* Reset */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

/* Root vars */
:root {
  --ink:    #1A1209;
  --pink:   #E8547A;
  --gold:   #C9A84C;
  --green:  #4A9B6F;
  --blue:   #2B4B7E;
  --cream:  #e8d5b0;
  --muted:  #8a7060;
  --card-bg: #23180d;
  --border:  #3a2510;
}

body {
  background: var(--ink);
  color: var(--cream);
  font-family: 'Noto Sans TC', sans-serif;
  line-height: 1.6;
}

/* ── NAV ── */
.site-nav {
  position: fixed; top: 0; left: 0; right: 0; z-index: 100;
  background: rgba(26,18,9,0.92);
  border-bottom: 2px solid var(--pink);
  backdrop-filter: blur(8px);
  padding: 12px 32px;
  display: flex; align-items: center; justify-content: space-between;
}
.site-nav .logo {
  font-family: 'Noto Serif TC', serif;
  font-size: 1.3rem; font-weight: 900;
  color: var(--pink);
  letter-spacing: 4px;
  text-decoration: none;
  text-shadow: 0 0 16px rgba(232,84,122,0.4);
}
.site-nav .nav-links { display: flex; gap: 24px; list-style: none; }
.site-nav .nav-links a {
  color: var(--gold); font-size: 0.82rem;
  text-decoration: none; letter-spacing: 1px;
  transition: color 0.2s;
}
.site-nav .nav-links a:hover { color: var(--pink); }

/* ── FOOTER ── */
.site-footer {
  background: #120d07;
  border-top: 1px solid var(--border);
  text-align: center;
  padding: 20px 16px;
  font-size: 0.72rem;
  color: var(--muted);
}

/* ── PRODUCT CARD ── */
.prod-card {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 14px 12px;
  text-align: center;
  text-decoration: none;
  display: flex; flex-direction: column; align-items: center;
  transition: border-color 0.25s, transform 0.25s, box-shadow 0.25s;
}
.prod-card:hover {
  border-color: var(--pink);
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(232,84,122,0.2);
}
.prod-card img {
  width: 100%; height: 140px;
  object-fit: contain; border-radius: 8px;
  background: rgba(232,84,122,0.05);
  margin-bottom: 10px;
}
.prod-card .card-name {
  font-size: 0.82rem; font-weight: 600;
  color: var(--cream); margin-bottom: 4px;
}
.prod-card .card-price {
  font-size: 0.9rem; font-weight: 700;
  color: var(--gold); margin-bottom: 10px;
}
.prod-card .card-btn {
  width: 100%;
  background: rgba(232,84,122,0.12);
  border: 1px solid rgba(232,84,122,0.35);
  color: var(--pink);
  border-radius: 20px; padding: 6px 0;
  font-size: 0.75rem; cursor: pointer;
  font-family: 'Noto Sans TC', sans-serif;
  transition: background 0.2s;
}
.prod-card .card-btn:hover { background: rgba(232,84,122,0.22); }

/* ── BUTTONS ── */
.btn-primary {
  background: linear-gradient(135deg, var(--pink), var(--gold));
  color: var(--ink); border: none;
  border-radius: 8px; padding: 13px 0;
  font-size: 0.92rem; font-weight: 700;
  font-family: 'Noto Sans TC', sans-serif;
  cursor: pointer; width: 100%;
  letter-spacing: 1px;
  box-shadow: 0 4px 18px rgba(232,84,122,0.38);
  transition: opacity 0.2s, transform 0.15s;
}
.btn-primary:hover { opacity: 0.9; transform: translateY(-1px); }

.btn-secondary {
  background: transparent;
  color: var(--gold); border: 1.5px solid var(--gold);
  border-radius: 8px; padding: 10px 0;
  font-size: 0.85rem;
  font-family: 'Noto Sans TC', sans-serif;
  cursor: pointer; width: 100%;
  transition: background 0.2s;
}
.btn-secondary:hover { background: rgba(201,168,76,0.1); }

/* ── SPEC TABLE (商品詳情頁) ── */
.spec-table { width: 100%; border-collapse: collapse; margin-bottom: 14px; }
.spec-table tr { border-bottom: 1px solid rgba(255,255,255,0.06); }
.spec-table td { padding: 7px 4px; font-size: 0.78rem; }
.spec-table td:first-child { color: var(--muted); white-space: nowrap; width: 90px; }
.spec-table td:last-child { color: var(--cream); }

/* ── FAQ ACCORDION ── */
.faq-list { display: flex; flex-direction: column; gap: 8px; }
.faq-item { border: 1px solid rgba(43,75,126,0.4); border-radius: 8px; overflow: hidden; }
.faq-q {
  padding: 11px 16px;
  background: rgba(43,75,126,0.15);
  color: var(--cream);
  font-size: 0.8rem; font-weight: 600;
  cursor: pointer;
  display: flex; justify-content: space-between; align-items: center;
  user-select: none;
}
.faq-q .arrow { color: var(--blue); font-size: 1rem; transition: transform 0.25s; }
.faq-item.open .faq-q .arrow { transform: rotate(180deg); }
.faq-a {
  padding: 0 16px;
  max-height: 0; overflow: hidden;
  font-size: 0.77rem; color: #c8b898; line-height: 1.8;
  transition: max-height 0.3s ease, padding 0.3s ease;
  background: rgba(43,75,126,0.07);
  border-top: 0px solid rgba(43,75,126,0.2);
}
.faq-item.open .faq-a {
  max-height: 200px;
  padding: 10px 16px;
  border-top-width: 1px;
}

/* ── INGREDIENT PILLS ── */
.ingr-pills { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.ingr-pill {
  background: rgba(74,155,111,0.12);
  border: 1px solid rgba(74,155,111,0.4);
  border-radius: 20px; padding: 4px 14px;
  font-size: 0.75rem; color: var(--green);
}
.ingr-pill strong { color: #a8d4b8; }

/* ── SECTION BLOCKS (商品詳情) ── */
.content-section { border-top: 1px solid rgba(255,255,255,0.07); padding: 16px 0; }
.content-section h3 { font-size: 0.85rem; font-weight: 700; color: var(--gold); margin-bottom: 10px; }
.content-section ul { padding-left: 1.2rem; font-size: 0.78rem; color: #c8b898; line-height: 1.9; }
.content-section ul li::marker { color: var(--pink); }
.content-section p { font-size: 0.78rem; color: #c8b898; line-height: 1.9; }

/* ── BREADCRUMB ── */
.breadcrumb {
  padding: 10px 32px;
  font-size: 0.72rem; color: var(--muted);
  background: #23180d;
  border-bottom: 1px solid var(--border);
  margin-top: 56px; /* nav height */
}
.breadcrumb a { color: var(--muted); text-decoration: none; }
.breadcrumb a:hover { color: var(--pink); }

/* ── RELATED GRID ── */
.related-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  padding: 0 32px 32px;
}

/* ── UTILITY ── */
.page-wrap { padding-top: 56px; } /* compensate fixed nav */
.section-title {
  font-size: 0.75rem; letter-spacing: 2px;
  text-transform: uppercase; color: var(--muted);
  margin-bottom: 16px;
}
```

- [ ] **Step 2: 確認字型能載入**

用瀏覽器開啟任意 HTML 引入此 CSS，DevTools → Network，確認 fonts.googleapis.com 請求回 200。

- [ ] **Step 3: Commit**

```bash
git add assets/style.css
git commit -m "feat: add shared stylesheet with ink color palette"
```

---

## Task 2: 建立蓉兒客服 assets/chat.js

**Files:**
- Create: `assets/chat.js`

- [ ] **Step 1: 建立 chat.js（FAB toggle + FAQ 關鍵字比對）**

```js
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
  const fab     = document.getElementById('chat-fab');
  const win     = document.getElementById('chat-win');
  const closeBtn= document.getElementById('chat-close');
  const input   = document.getElementById('chat-input');
  const sendBtn = document.getElementById('chat-send');
  const msgs    = document.getElementById('chat-messages');

  if (!fab) return; // 頁面未掛載 chat 元件時跳過

  // Toggle open/close
  fab.addEventListener('click', () => {
    const open = win.classList.toggle('open');
    fab.setAttribute('aria-expanded', open);
  });
  closeBtn.addEventListener('click', () => {
    win.classList.remove('open');
    fab.setAttribute('aria-expanded', false);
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
    div.innerHTML = `
      <div class="msg-sender">${who === 'rong' ? '蓉兒' : '您'}</div>
      <div class="msg-bubble">${text}</div>
    `;
    msgs.appendChild(div);
    msgs.scrollTop = msgs.scrollHeight;
  }
});
```

- [ ] **Step 2: 確認邏輯正確（console 驗證）**

在瀏覽器 Console 貼入：

```js
// 手動測試 rongMatch（在引入 chat.js 的頁面執行）
console.assert(rongMatch('幾天到貨') === '台灣本島一般 2～3 個工作天，離島請加 1～2 天喔！', '到貨 FAIL');
console.assert(rongMatch('包裝隱密嗎') !== DEFAULT_ANS, '包裝 FAIL');
console.assert(rongMatch('今天天氣好') === DEFAULT_ANS, 'DEFAULT FAIL');
console.log('chat.js 邏輯測試通過');
```

預期：全部 PASS，印出「chat.js 邏輯測試通過」。

- [ ] **Step 3: Commit**

```bash
git add assets/chat.js
git commit -m "feat: add Ronger chat widget with FAQ keyword matching"
```

---

## Task 3: 建立 index.html 首頁

**Files:**
- Create: `index.html`

- [ ] **Step 1: 建立完整 index.html**

```html
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>桃花島 — 私密嚴選</title>
  <link rel="stylesheet" href="assets/style.css"/>
  <style>
    /* ── HERO ── */
    .hero {
      min-height: 100vh;
      background:
        radial-gradient(ellipse at 18% 25%, rgba(232,84,122,0.18) 0%, transparent 55%),
        radial-gradient(ellipse at 78% 65%, rgba(74,155,111,0.12) 0%, transparent 50%),
        radial-gradient(ellipse at 58% 18%, rgba(201,168,76,0.08) 0%, transparent 40%),
        linear-gradient(160deg, #0d0805 0%, #1a1209 45%, #0e0a05 100%);
      display: flex; align-items: center; justify-content: center;
      position: relative; overflow: hidden;
      padding-top: 56px;
    }

    /* Ink blobs */
    .ink-blob {
      position: absolute; border-radius: 50%;
      filter: blur(40px); pointer-events: none;
    }
    .ink-blob-1 { width: 320px; height: 120px; background: rgba(232,84,122,0.07); top: 12%; left: -4%; transform: rotate(-18deg); }
    .ink-blob-2 { width: 250px; height: 90px;  background: rgba(74,155,111,0.06);  bottom: 18%; right: -2%; transform: rotate(22deg); }
    .ink-blob-3 { width: 180px; height: 70px;  background: rgba(201,168,76,0.05);  top: 55%; left: 58%; transform: rotate(-32deg); }

    /* Falling petals */
    .petals-wrap { position: absolute; inset: 0; pointer-events: none; overflow: hidden; }
    .petal {
      position: absolute;
      width: 10px; height: 10px;
      background: rgba(232,84,122,0.55);
      border-radius: 50% 0 50% 0;
      animation: fall linear infinite;
    }
    .petal:nth-child(1) { left: 10%; animation-duration: 5s;   animation-delay: 0s;   top: -20px; opacity: 0.7; }
    .petal:nth-child(2) { left: 28%; animation-duration: 6.5s; animation-delay: 1.8s; top: -20px; opacity: 0.4; width:7px; height:7px; }
    .petal:nth-child(3) { left: 52%; animation-duration: 4s;   animation-delay: 0.7s; top: -20px; opacity: 0.6; width:12px; height:12px; }
    .petal:nth-child(4) { left: 74%; animation-duration: 7s;   animation-delay: 2.5s; top: -20px; opacity: 0.35; width:8px; height:8px; }
    .petal:nth-child(5) { left: 88%; animation-duration: 5.5s; animation-delay: 4s;   top: -20px; opacity: 0.5; }
    @keyframes fall {
      0%   { transform: translateY(0)    rotate(0deg);   opacity: 0.8; }
      100% { transform: translateY(105vh) rotate(420deg); opacity: 0; }
    }

    /* Hero content */
    .hero-content { text-align: center; position: relative; z-index: 2; }
    .hero-title {
      font-family: 'Noto Serif TC', serif;
      font-size: clamp(3rem, 8vw, 5.5rem);
      font-weight: 900; letter-spacing: 12px;
      background: linear-gradient(135deg, #E8547A 0%, #C9A84C 55%, #f5e6c8 100%);
      -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      background-clip: text;
      line-height: 1; margin-bottom: 10px;
    }
    .hero-sub {
      font-size: 0.9rem; letter-spacing: 4px;
      color: rgba(232,212,176,0.55); margin-bottom: 32px;
    }
    .hero-cta {
      display: inline-block;
      background: linear-gradient(135deg, #E8547A, #C9A84C);
      color: #1A1209; font-weight: 700; font-size: 0.9rem;
      padding: 13px 36px; border-radius: 28px;
      text-decoration: none; letter-spacing: 2px;
      box-shadow: 0 6px 22px rgba(232,84,122,0.42);
      transition: opacity 0.2s, transform 0.2s;
    }
    .hero-cta:hover { opacity: 0.88; transform: translateY(-2px); }

    /* ── PRODUCTS SECTION ── */
    .products-section { padding: 64px 32px; }
    .products-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 20px;
      max-width: 1000px; margin: 0 auto;
    }
  </style>
</head>
<body>

  <!-- NAV -->
  <nav class="site-nav">
    <a href="index.html" class="logo">桃花島</a>
    <ul class="nav-links">
      <li><a href="#products">商品</a></li>
      <li><a href="#">購物須知</a></li>
      <li><a href="#">客服蓉兒</a></li>
      <li><a href="#">貨態查詢</a></li>
    </ul>
  </nav>

  <!-- HERO -->
  <section class="hero" id="hero">
    <div class="ink-blob ink-blob-1"></div>
    <div class="ink-blob ink-blob-2"></div>
    <div class="ink-blob ink-blob-3"></div>
    <div class="petals-wrap">
      <div class="petal"></div><div class="petal"></div><div class="petal"></div>
      <div class="petal"></div><div class="petal"></div>
    </div>
    <div class="hero-content">
      <h1 class="hero-title">桃花島</h1>
      <p class="hero-sub">花開彼岸 · 私密嚴選</p>
      <a href="#products" class="hero-cta">🌸 立即選購</a>
    </div>
  </section>

  <!-- PRODUCTS -->
  <section class="products-section" id="products">
    <p class="section-title" style="text-align:center;">嚴選商品</p>
    <div class="products-grid">

      <a href="goods/cialis-4.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/fa048a0e587757a3c1dc26f4e5ae9515.jpg" alt="犀利士 Cialis 4粒盒裝" loading="lazy"/>
        <span class="card-name">犀利士 Cialis 4粒盒裝</span>
        <span class="card-price">NT$1,480</span>
        <button class="card-btn">+ 加入購物車</button>
      </a>

      <a href="goods/cialis-30.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/221c8e6d77c00259359745991994e191.jpg" alt="犀利士 Cialis 30粒瓶裝" loading="lazy"/>
        <span class="card-name">犀利士 Cialis 30粒瓶裝</span>
        <span class="card-price">NT$4,280</span>
        <button class="card-btn">+ 加入購物車</button>
      </a>

      <a href="goods/tadarise-5.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/5289f4fe1420134bd2a271f9f11b8eff.jpg" alt="犀利士 Tadarise-5 每日錠" loading="lazy"/>
        <span class="card-name">犀利士 Tadarise-5 每日錠</span>
        <span class="card-price">NT$1,180</span>
        <button class="card-btn">+ 加入購物車</button>
      </a>

      <a href="goods/extra-super-tadarise.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/d0e3ba1cbc9881cc3e0035a47cbd5cab.png" alt="超級犀利士希愛力雙效" loading="lazy"/>
        <span class="card-name">超級犀利士希愛力雙效</span>
        <span class="card-price">NT$1,980</span>
        <button class="card-btn">+ 加入購物車</button>
      </a>

    </div>
  </section>

  <!-- FOOTER -->
  <footer class="site-footer">
    © 2026 桃花島 · 保護您的隱私是我們的使命 · LINE: @taohuadao
  </footer>

  <!-- RONG CHAT WIDGET -->
  <style>
    #chat-fab {
      position: fixed; bottom: 28px; right: 28px; z-index: 200;
      width: 58px; height: 58px; border-radius: 50%; border: none; cursor: pointer;
      background: radial-gradient(circle at 38% 35%, #e8547a, #c9a84c);
      font-size: 1.6rem;
      box-shadow: 0 4px 22px rgba(232,84,122,0.55);
      transition: transform 0.2s;
    }
    #chat-fab:hover { transform: scale(1.08); }

    #chat-win {
      position: fixed; bottom: 96px; right: 28px; z-index: 200;
      width: 350px; max-height: 480px;
      background: #23180d;
      border: 1.5px solid rgba(232,84,122,0.35);
      border-radius: 16px;
      display: none; flex-direction: column;
      box-shadow: 0 10px 36px rgba(0,0,0,0.55);
      overflow: hidden;
    }
    #chat-win.open { display: flex; }

    .chat-header {
      background: linear-gradient(135deg, #2e1a0a, #1a0d05);
      padding: 14px 16px;
      border-bottom: 1px solid rgba(232,84,122,0.2);
      display: flex; align-items: center; gap: 10px;
    }
    .chat-avatar {
      width: 40px; height: 40px; border-radius: 50%;
      background: linear-gradient(135deg, #e8547a, #c9a84c);
      display: flex; align-items: center; justify-content: center;
      font-size: 1.4rem; border: 2px solid rgba(232,84,122,0.4);
      box-shadow: 0 0 12px rgba(232,84,122,0.35);
    }
    .chat-header-info .name { font-size: 0.9rem; font-weight: 700; color: #f5e6c8; }
    .chat-header-info .status { font-size: 0.65rem; color: #4A9B6F; display:flex; align-items:center; gap:4px; }
    .chat-header-info .status::before { content:''; display:inline-block; width:6px; height:6px; border-radius:50%; background:#4A9B6F; }
    #chat-close { margin-left: auto; background: none; border: none; color: #6a5040; font-size: 1.1rem; cursor: pointer; }

    #chat-messages {
      flex: 1; overflow-y: auto; padding: 12px; display: flex; flex-direction: column; gap: 10px;
      max-height: 280px;
    }
    .msg { max-width: 85%; }
    .msg-rong { align-self: flex-start; }
    .msg-user  { align-self: flex-end; }
    .msg .msg-sender { font-size: 0.62rem; color: #6a5040; margin-bottom: 3px; }
    .msg-user .msg-sender { text-align: right; }
    .msg-rong .msg-bubble {
      background: rgba(43,75,126,0.25); border: 1px solid rgba(43,75,126,0.3);
      color: #e8d5b0; border-radius: 12px 12px 12px 3px;
      padding: 8px 12px; font-size: 0.78rem; line-height: 1.6;
    }
    .msg-user .msg-bubble {
      background: rgba(232,84,122,0.18); border: 1px solid rgba(232,84,122,0.3);
      color: #f5e6c8; border-radius: 12px 12px 3px 12px;
      padding: 8px 12px; font-size: 0.78rem; line-height: 1.6;
    }

    .chat-quick { padding: 8px 12px; display: flex; flex-wrap: wrap; gap: 5px; }
    .quick-btn {
      background: rgba(201,168,76,0.09); border: 1px solid rgba(201,168,76,0.28);
      color: #C9A84C; border-radius: 16px; padding: 4px 11px;
      font-size: 0.68rem; cursor: pointer;
      font-family: 'Noto Sans TC', sans-serif;
      transition: background 0.15s;
    }
    .quick-btn:hover { background: rgba(201,168,76,0.18); }

    .chat-input-row {
      border-top: 1px solid rgba(255,255,255,0.06);
      padding: 10px 12px; display: flex; gap: 8px; align-items: center;
    }
    #chat-input {
      flex: 1; background: rgba(255,255,255,0.05);
      border: 1px solid #3a2510; border-radius: 20px;
      padding: 7px 14px; font-size: 0.76rem; color: #e8d5b0;
      font-family: 'Noto Sans TC', sans-serif; outline: none;
    }
    #chat-input::placeholder { color: #6a5040; }
    #chat-send {
      width: 34px; height: 34px; border-radius: 50%; border: none;
      background: #E8547A; color: white; font-size: 0.9rem;
      cursor: pointer; flex-shrink: 0;
      transition: opacity 0.2s;
    }
    #chat-send:hover { opacity: 0.85; }
  </style>

  <button id="chat-fab" aria-label="開啟客服蓉兒" aria-expanded="false">🌸</button>

  <div id="chat-win" role="dialog" aria-label="蓉兒客服視窗">
    <div class="chat-header">
      <div class="chat-avatar">🌸</div>
      <div class="chat-header-info">
        <div class="name">蓉兒</div>
        <div class="status">線上中</div>
      </div>
      <button id="chat-close" aria-label="關閉">✕</button>
    </div>

    <div id="chat-messages">
      <div class="msg msg-rong">
        <div class="msg-sender">蓉兒</div>
        <div class="msg-bubble">蓉兒在這裡～有什麼要問的嗎？😏<br/>別害羞，蓉兒什麼都懂的！</div>
      </div>
    </div>

    <div class="chat-quick">
      <button class="quick-btn" data-q="怎麼訂購">怎麼訂購？</button>
      <button class="quick-btn" data-q="幾天到貨">幾天到貨？</button>
      <button class="quick-btn" data-q="安全嗎">安全嗎？</button>
      <button class="quick-btn" data-q="包裝隱密嗎">包裝隱密？</button>
    </div>

    <div class="chat-input-row">
      <input id="chat-input" type="text" placeholder="輸入訊息..." autocomplete="off"/>
      <button id="chat-send">➤</button>
    </div>
  </div>

  <script src="assets/chat.js"></script>
</body>
</html>
```

- [ ] **Step 2: 瀏覽器確認 index.html**

用 VS Code Live Server 或直接開 `index.html`，確認：
- Hero 桃花飄落動畫可見
- 4 張商品卡片圖片從 CDN 載入
- 右下角 🌸 FAB 顯示
- 點 FAB → 蓉兒視窗展開
- 輸入「幾天到貨」→ 蓉兒回覆正確答案

- [ ] **Step 3: Commit**

```bash
git add index.html
git commit -m "feat: add homepage with hero, product grid, and Ronger chat widget"
```

---

## Task 4: 建立商品詳情頁模板 goods/extra-super-tadarise.html

**Files:**
- Create: `goods/extra-super-tadarise.html`

- [ ] **Step 1: 建立 goods/ 目錄與第一個商品頁**

```html
<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>超級犀利士希愛力雙效 — 桃花島</title>
  <link rel="stylesheet" href="../assets/style.css"/>
  <style>
    .prod-main {
      display: grid;
      grid-template-columns: 260px 1fr;
      gap: 32px;
      padding: 32px;
      max-width: 1000px; margin: 0 auto;
    }
    @media (max-width: 680px) {
      .prod-main { grid-template-columns: 1fr; }
    }

    /* Image column */
    .prod-img-col {}
    .prod-main-img {
      width: 100%; border-radius: 12px;
      border: 1.5px solid rgba(232,84,122,0.3);
      box-shadow: 0 0 28px rgba(232,84,122,0.1), 0 0 0 1px rgba(232,84,122,0.08);
      background: rgba(232,84,122,0.04);
      display: block;
    }

    /* Info column */
    .prod-badge {
      display: inline-block;
      background: rgba(232,84,122,0.15); border: 1px solid #E8547A;
      color: #E8547A; font-size: 0.68rem;
      padding: 3px 12px; border-radius: 20px; margin-bottom: 8px;
    }
    .prod-name {
      font-family: 'Noto Serif TC', serif;
      font-size: 1.3rem; font-weight: 700;
      color: #f5e6c8; line-height: 1.4; margin-bottom: 4px;
    }
    .prod-name-en { font-size: 0.8rem; color: #8a7060; margin-bottom: 14px; }
    .prod-price-row { display: flex; align-items: baseline; gap: 10px; margin-bottom: 16px; }
    .prod-price { font-size: 1.8rem; font-weight: 700; color: #C9A84C; text-shadow: 0 0 12px rgba(201,168,76,0.35); }
    .prod-unit { font-size: 0.75rem; color: #8a7060; }
    .btn-gap { height: 10px; }

    /* Content area */
    .prod-content { padding: 0 32px 32px; max-width: 1000px; margin: 0 auto; }

    /* Related */
    .related-section { padding: 0 32px 40px; }
    .related-section h3 { font-size: 0.85rem; font-weight: 700; color: #C9A84C; margin-bottom: 16px; }
  </style>
</head>
<body>

  <!-- NAV -->
  <nav class="site-nav">
    <a href="../index.html" class="logo">桃花島</a>
    <ul class="nav-links">
      <li><a href="../index.html#products">商品</a></li>
      <li><a href="#">購物須知</a></li>
      <li><a href="#">客服蓉兒</a></li>
      <li><a href="#">貨態查詢</a></li>
    </ul>
  </nav>

  <!-- BREADCRUMB -->
  <div class="breadcrumb">
    <a href="../index.html">首頁</a> › <a href="../index.html#products">商品</a> › 超級犀利士希愛力雙效
  </div>

  <!-- PRODUCT MAIN -->
  <div class="prod-main">

    <!-- Left: Image -->
    <div class="prod-img-col">
      <img class="prod-main-img"
        src="https://cialispros.com/wp-content/uploads/product/d0e3ba1cbc9881cc3e0035a47cbd5cab.png"
        alt="超級犀利士希愛力雙效"/>
    </div>

    <!-- Right: Info -->
    <div>
      <span class="prod-badge">🌸 桃花島嚴選</span>
      <h1 class="prod-name">超級犀利士希愛力雙效</h1>
      <p class="prod-name-en">Extra Super Tadarise · 10粒/板</p>

      <div class="ingr-pills">
        <div class="ingr-pill">他達拉非 <strong>40mg</strong></div>
        <div class="ingr-pill">達泊西汀 <strong>60mg</strong></div>
      </div>

      <table class="spec-table">
        <tr><td>每粒容量</td><td>100mg（Tadalafil 40mg + Dapoxetine 60mg）</td></tr>
        <tr><td>規格</td><td>10粒 / 板</td></tr>
        <tr><td>製造廠商</td><td>Sunrise 桑瑞製藥廠（印度）</td></tr>
        <tr><td>保存方式</td><td>密封陰涼乾燥處（30°C 以下）</td></tr>
        <tr><td>保存期限</td><td>36 個月</td></tr>
      </table>

      <div class="prod-price-row">
        <span class="prod-price">NT$1,980</span>
        <span class="prod-unit">/ 板（10粒）</span>
      </div>

      <button class="btn-primary">🛒 立即訂購</button>
      <div class="btn-gap"></div>
      <button class="btn-secondary">＋ 加入購物車</button>
    </div>
  </div>

  <!-- CONTENT SECTIONS -->
  <div class="prod-content">

    <div class="content-section">
      <h3>⚡ 主要功效</h3>
      <p>雙重功效，同時改善勃起功能障礙（ED）與早洩（PE）。Tadalafil 效果可持續 24～36 小時，讓您從容享受親密時光。</p>
    </div>

    <div class="content-section">
      <h3>📋 使用說明</h3>
      <ul>
        <li>建議於性生活前 1～3 小時服用</li>
        <li>初次使用建議從半顆開始，評估個人耐受性</li>
        <li>每日最多服用一次，請勿超量</li>
        <li>以開水整顆吞服，避免與葡萄柚汁同時服用</li>
      </ul>
    </div>

    <div class="content-section">
      <h3>⚠️ 注意事項</h3>
      <ul>
        <li>可能出現頭暈、潮紅、噁心等輕微副作用，通常數小時內自行消退</li>
        <li>不可與硝酸鹽類藥物（如硝化甘油）併用</li>
        <li>未成年人禁止使用</li>
        <li>心臟病、高血壓、低血壓、腎功能不全患者禁止服用</li>
        <li>孕婦及哺乳期女性禁用</li>
        <li>若出現胸痛或持續勃起超過 4 小時，請立即就醫</li>
      </ul>
    </div>

    <div class="content-section">
      <h3>💬 常見問題 Q&amp;A</h3>
      <div class="faq-list">
        <div class="faq-item">
          <div class="faq-q">這個產品有副作用嗎？<span class="arrow">▾</span></div>
          <div class="faq-a">可能出現頭暈、潮紅、噁心等輕微副作用，通常會在數小時內自行消退。若有嚴重不適請立即停用並就醫。</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">幾天可以到貨？<span class="arrow">▾</span></div>
          <div class="faq-a">台灣本島一般 2～3 個工作天，離島請加 1～2 天。訂購後可至「貨態查詢」頁面追蹤包裹。</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">包裝是否隱密？<span class="arrow">▾</span></div>
          <div class="faq-a">所有商品均以普通紙箱隱密包裝，外部不含任何商品相關標示，保護您的隱私。</div>
        </div>
        <div class="faq-item">
          <div class="faq-q">和威而鋼有什麼不同？<span class="arrow">▾</span></div>
          <div class="faq-a">犀利士（Tadalafil）效果長達 36 小時，威而鋼（Sildenafil）約 4-6 小時。本品額外含達泊西汀，可同時改善早洩問題，屬雙效配方。</div>
        </div>
      </div>
    </div>

  </div>

  <!-- RELATED PRODUCTS -->
  <div class="related-section">
    <h3>🌸 相關商品推薦</h3>
    <div class="related-grid">
      <a href="cialis-4.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/fa048a0e587757a3c1dc26f4e5ae9515.jpg" alt="犀利士 4粒" loading="lazy"/>
        <span class="card-name">犀利士 Cialis 4粒盒裝</span>
        <span class="card-price">NT$1,480</span>
      </a>
      <a href="cialis-30.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/221c8e6d77c00259359745991994e191.jpg" alt="犀利士 30粒" loading="lazy"/>
        <span class="card-name">犀利士 Cialis 30粒瓶裝</span>
        <span class="card-price">NT$4,280</span>
      </a>
      <a href="tadarise-5.html" class="prod-card">
        <img src="https://cialispros.com/wp-content/uploads/product/5289f4fe1420134bd2a271f9f11b8eff.jpg" alt="每日錠" loading="lazy"/>
        <span class="card-name">犀利士 Tadarise-5 每日錠</span>
        <span class="card-price">NT$1,180</span>
      </a>
    </div>
  </div>

  <!-- FOOTER -->
  <footer class="site-footer">
    © 2026 桃花島 · 保護您的隱私是我們的使命 · LINE: @taohuadao
  </footer>

  <!-- FAQ accordion JS (inline, no external dep) -->
  <script>
    document.querySelectorAll('.faq-q').forEach(q => {
      q.addEventListener('click', () => {
        q.closest('.faq-item').classList.toggle('open');
      });
    });
  </script>

  <!-- RONG CHAT WIDGET (same as index.html) -->
  <style>
    #chat-fab { position:fixed;bottom:28px;right:28px;z-index:200;width:58px;height:58px;border-radius:50%;border:none;cursor:pointer;background:radial-gradient(circle at 38% 35%,#e8547a,#c9a84c);font-size:1.6rem;box-shadow:0 4px 22px rgba(232,84,122,.55);transition:transform .2s; }
    #chat-fab:hover{transform:scale(1.08);}
    #chat-win{position:fixed;bottom:96px;right:28px;z-index:200;width:350px;max-height:480px;background:#23180d;border:1.5px solid rgba(232,84,122,.35);border-radius:16px;display:none;flex-direction:column;box-shadow:0 10px 36px rgba(0,0,0,.55);overflow:hidden;}
    #chat-win.open{display:flex;}
    .chat-header{background:linear-gradient(135deg,#2e1a0a,#1a0d05);padding:14px 16px;border-bottom:1px solid rgba(232,84,122,.2);display:flex;align-items:center;gap:10px;}
    .chat-avatar{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#e8547a,#c9a84c);display:flex;align-items:center;justify-content:center;font-size:1.4rem;border:2px solid rgba(232,84,122,.4);}
    .chat-header-info .name{font-size:.9rem;font-weight:700;color:#f5e6c8;}
    .chat-header-info .status{font-size:.65rem;color:#4A9B6F;display:flex;align-items:center;gap:4px;}
    .chat-header-info .status::before{content:'';display:inline-block;width:6px;height:6px;border-radius:50%;background:#4A9B6F;}
    #chat-close{margin-left:auto;background:none;border:none;color:#6a5040;font-size:1.1rem;cursor:pointer;}
    #chat-messages{flex:1;overflow-y:auto;padding:12px;display:flex;flex-direction:column;gap:10px;max-height:280px;}
    .msg{max-width:85%;}.msg-rong{align-self:flex-start;}.msg-user{align-self:flex-end;}
    .msg .msg-sender{font-size:.62rem;color:#6a5040;margin-bottom:3px;}.msg-user .msg-sender{text-align:right;}
    .msg-rong .msg-bubble{background:rgba(43,75,126,.25);border:1px solid rgba(43,75,126,.3);color:#e8d5b0;border-radius:12px 12px 12px 3px;padding:8px 12px;font-size:.78rem;line-height:1.6;}
    .msg-user .msg-bubble{background:rgba(232,84,122,.18);border:1px solid rgba(232,84,122,.3);color:#f5e6c8;border-radius:12px 12px 3px 12px;padding:8px 12px;font-size:.78rem;line-height:1.6;}
    .chat-quick{padding:8px 12px;display:flex;flex-wrap:wrap;gap:5px;}
    .quick-btn{background:rgba(201,168,76,.09);border:1px solid rgba(201,168,76,.28);color:#C9A84C;border-radius:16px;padding:4px 11px;font-size:.68rem;cursor:pointer;font-family:'Noto Sans TC',sans-serif;}
    .quick-btn:hover{background:rgba(201,168,76,.18);}
    .chat-input-row{border-top:1px solid rgba(255,255,255,.06);padding:10px 12px;display:flex;gap:8px;align-items:center;}
    #chat-input{flex:1;background:rgba(255,255,255,.05);border:1px solid #3a2510;border-radius:20px;padding:7px 14px;font-size:.76rem;color:#e8d5b0;font-family:'Noto Sans TC',sans-serif;outline:none;}
    #chat-input::placeholder{color:#6a5040;}
    #chat-send{width:34px;height:34px;border-radius:50%;border:none;background:#E8547A;color:white;font-size:.9rem;cursor:pointer;}
  </style>

  <button id="chat-fab" aria-label="開啟客服蓉兒" aria-expanded="false">🌸</button>
  <div id="chat-win" role="dialog" aria-label="蓉兒客服視窗">
    <div class="chat-header">
      <div class="chat-avatar">🌸</div>
      <div class="chat-header-info"><div class="name">蓉兒</div><div class="status">線上中</div></div>
      <button id="chat-close" aria-label="關閉">✕</button>
    </div>
    <div id="chat-messages">
      <div class="msg msg-rong"><div class="msg-sender">蓉兒</div><div class="msg-bubble">蓉兒在這裡～有什麼要問的嗎？😏<br/>別害羞，蓉兒什麼都懂的！</div></div>
    </div>
    <div class="chat-quick">
      <button class="quick-btn" data-q="怎麼訂購">怎麼訂購？</button>
      <button class="quick-btn" data-q="幾天到貨">幾天到貨？</button>
      <button class="quick-btn" data-q="安全嗎">安全嗎？</button>
      <button class="quick-btn" data-q="包裝隱密嗎">包裝隱密？</button>
    </div>
    <div class="chat-input-row">
      <input id="chat-input" type="text" placeholder="輸入訊息..." autocomplete="off"/>
      <button id="chat-send">➤</button>
    </div>
  </div>
  <script src="../assets/chat.js"></script>

</body>
</html>
```

- [ ] **Step 2: 瀏覽器確認**

開啟 `goods/extra-super-tadarise.html`，確認：
- 商品圖從 CDN 正常顯示
- 規格表排版正確
- 點 FAQ 項目 → 展開/收合動畫正常
- 蓉兒 FAB 運作正常
- 相關商品 3 張卡片顯示

- [ ] **Step 3: Commit**

```bash
git add goods/extra-super-tadarise.html
git commit -m "feat: add product detail page for Extra Super Tadarise"
```

---

## Task 5: 建立其餘 3 個商品頁

**Files:**
- Create: `goods/cialis-4.html`
- Create: `goods/cialis-30.html`
- Create: `goods/tadarise-5.html`

> 每個頁面結構與 Task 4 完全相同，僅替換以下欄位。

### goods/cialis-4.html 替換內容

```
<title>犀利士 Cialis 4粒盒裝 — 桃花島</title>

breadcrumb: › 犀利士 Cialis 4粒盒裝

img src: https://cialispros.com/wp-content/uploads/product/fa048a0e587757a3c1dc26f4e5ae9515.jpg
img alt: 犀利士 Cialis 4粒盒裝

prod-name: 犀利士 Cialis 4粒盒裝
prod-name-en: Cialis · 4粒/盒

ingr-pills:
  <div class="ingr-pill">他達拉非 <strong>20mg</strong></div>

spec-table:
  每粒容量  |  20mg（Tadalafil）
  規格      |  4粒 / 盒
  製造廠商  |  美國禮來（Lilly）
  保存方式  |  密封陰涼乾燥處（30°C 以下）
  保存期限  |  36 個月

prod-price: NT$1,480
prod-unit: / 盒（4粒）

功效: 全球最暢銷 ED 治療藥物，美國禮來原廠正品。效果可持續長達 36 小時，被稱為「週末藥丸」，無需空腹服用，作用平穩副作用低。

使用說明:
  - 建議劑量：1顆（20mg），於性行為前 30～60 分鐘服用
  - 需有性刺激才會發生作用
  - 以開水整顆吞服，避免與葡萄柚汁同時服用
  - 每日最多一次

注意事項: （同 extra-super-tadarise.html，移除達泊西汀相關說明）

FAQ 第4題替換為:
  Q: 犀利士和威而鋼有什麼不同？
  A: 犀利士（Tadalafil）效果長達 36 小時，威而鋼（Sildenafil）約 4-6 小時。犀利士不受食物影響，更適合計畫性的親密生活。

相關商品: cialis-30.html / extra-super-tadarise.html / tadarise-5.html
```

### goods/cialis-30.html 替換內容

```
<title>犀利士 Cialis 30粒瓶裝 — 桃花島</title>

breadcrumb: › 犀利士 Cialis 30粒瓶裝

img src: https://cialispros.com/wp-content/uploads/product/221c8e6d77c00259359745991994e191.jpg
img alt: 犀利士 Cialis 30粒瓶裝

prod-name: 犀利士 Cialis 30粒瓶裝
prod-name-en: Cialis · 30粒/瓶

ingr-pills: （同 cialis-4.html）他達拉非 20mg

spec-table:
  每粒容量  |  20mg（Tadalafil）
  規格      |  30粒 / 瓶
  製造廠商  |  美國禮來（Lilly）
  保存方式  |  密封陰涼乾燥處
  保存期限  |  36 個月

prod-price: NT$4,280
prod-unit: / 瓶（30粒）

功效: 與 4 粒裝成分規格完全相同，瓶裝經濟實惠，適合長期保養使用者。平均每粒費用比盒裝更划算。

使用說明: （同 cialis-4.html）

相關商品: cialis-4.html / extra-super-tadarise.html / tadarise-5.html
```

### goods/tadarise-5.html 替換內容

```
<title>犀利士 Tadarise-5 每日錠 — 桃花島</title>

breadcrumb: › 犀利士 Tadarise-5 每日錠

img src: https://cialispros.com/wp-content/uploads/product/5289f4fe1420134bd2a271f9f11b8eff.jpg
img alt: 犀利士 Tadarise-5 每日錠

prod-name: 犀利士 Tadarise-5 每日錠
prod-name-en: Tadarise-5 · 10顆/板

ingr-pills:
  <div class="ingr-pill">他達拉非 <strong>5mg</strong></div>

spec-table:
  每粒容量  |  5mg（Tadalafil）
  規格      |  10顆 / 板
  製造廠商  |  Sunrise 桑瑞製藥廠（印度）
  保存方式  |  密封陰涼乾燥處（30°C 以下）
  保存期限  |  36 個月

prod-price: NT$1,180
prod-unit: / 板（10顆）

功效: 每日保養型配方，維持血液中穩定的 Tadalafil 濃度，讓每次親密行為都自然發生。有高達 80% 的使用者在三個月內明顯改善 ED 症狀，同時改善攝護腺肥大症狀。

使用說明:
  - 每日固定時間服用 1 顆（建議晚餐後半小時）
  - 連續服用 2～3 天開始見效，約第 5 天達到穩定濃度
  - 建議療程：輕度 30-60 天，中重度 60-100 天
  - 無需配合性行為時機，每日規律服用即可

FAQ 第4題替換為:
  Q: 每日錠和一般型有什麼不同？
  A: 每日錠（5mg）每天固定服用，讓藥物在體內維持穩定濃度，性行為時不需要提前規劃。一般型（20mg / 40mg）是需要時才服用，效果更強但需提前 30-60 分鐘服藥。

相關商品: cialis-4.html / cialis-30.html / extra-super-tadarise.html
```

- [ ] **Step 1: 依照上述差異，建立 3 個 HTML 檔（複製 extra-super-tadarise.html，替換對應內容）**

- [ ] **Step 2: 瀏覽器確認 3 頁**

逐一開啟，確認：圖片顯示正確、商品名稱/價格正確、FAQ 可展開收合。

- [ ] **Step 3: Commit**

```bash
git add goods/cialis-4.html goods/cialis-30.html goods/tadarise-5.html
git commit -m "feat: add remaining 3 product detail pages"
```

---

## Task 6: 部署到 Vercel

**Files:**
- 無新增（使用現有檔案）

- [ ] **Step 1: 確認所有連結正常**

在 index.html 點每一張商品卡片，確認跳到正確商品頁。
在商品頁點「相關商品」，確認跳到正確頁面。
點 Nav「首頁」連結，確認跳回 index.html。

- [ ] **Step 2: 最後一次 commit（含所有未 commit 檔案）**

```bash
git add .
git status  # 確認只有預期的檔案
git commit -m "chore: final review before deploy"
```

- [ ] **Step 3: 部署**

```bash
npx vercel --prod --scope jasonlee1002-coders-projects --yes
```

預期輸出：
```
✅  Production: https://web-taohuadao-xxx.vercel.app [3s]
```

- [ ] **Step 4: 確認線上版本**

複製 Vercel 給的 URL，在瀏覽器開啟，確認：
- 首頁桃花飄落動畫正常
- 商品圖從 CDN 載入
- 商品頁 FAQ 手風琴可用
- 蓉兒客服視窗可開啟並回應

- [ ] **Step 5: 更新 TASK.md 進度表**

在 `TASK.md` 的進度追蹤表更新所有步驟狀態為 ✅ 完成。

- [ ] **Step 6: 最終 Commit + 寫 PROGRESS_LOG**

```bash
git add TASK.md
git commit -m "docs: mark all tasks complete in TASK.md"
```

在 `~/.claude/shared_intel/PROGRESS_LOG.md` 最上方插入：
```
[2026-06-27] [CMO] [WEB_taohuadao] #feature 完成：桃花島水墨電商網站建置與部署。產出：https://web-taohuadao-xxx.vercel.app
```

---

## 自我審查結果

**Spec 覆蓋確認：**
- ✅ 首頁：Hero + 商品格 + 蓉兒 FAB → Task 3
- ✅ 商品詳情頁（4頁）→ Task 4 + 5
- ✅ 蓉兒 AI 客服 MVP → Task 2 + 3 + 4
- ✅ 水墨視覺效果 → Task 1（CSS）+ Task 3（Hero HTML）
- ✅ 色盤：#1A1209 底，桃紅/金/翠綠/靛藍 → Task 1 CSS vars
- ✅ 購物須知/貨態查詢佔位 → Task 3 Nav href="#"
- ✅ Vercel 部署 → Task 6
- ✅ 圖片直連 CDN → Task 3 + 4 + 5 img src

**Placeholder 掃描：** 無 TBD / TODO / 實作後補。

**型別/命名一致性：** `rongMatch()`、`#chat-fab`、`#chat-win`、`#chat-messages`、`.faq-item.open` 在 chat.js 與各 HTML 中命名一致。
