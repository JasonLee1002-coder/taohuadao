# 桃花島網站 — 設計規格 (Spec)

**日期：** 2026-06-27  
**負責：** CMO 前端模式  
**狀態：** ✅ 用戶審查通過，待實作

---

## 1. 專案概覽

| 項目 | 說明 |
|------|------|
| 品牌 | 桃花島 |
| 風格 | 彩色水墨（桃紅/翠綠/金/靛藍），深墨黑底 |
| 技術 | 純 HTML + CSS + JS（無 framework） |
| 部署 | Vercel（npx vercel --prod --scope jasonlee1002-coders-projects --yes） |
| AI 客服 | 蓉兒 — 預設 FAQ 回應（不串 API，MVP 版） |

---

## 2. 色盤（確認版）

| 角色 | 色碼 | 用途 |
|------|------|------|
| 底色 | `#1A1209` | 全頁深墨背景 |
| 桃紅（主） | `#E8547A` | Nav 底線、Badge、圖片邊框、按鈕漸層起 |
| 金黃（點綴） | `#C9A84C` | 價格、標題、按鈕漸層終、加入購物車框線 |
| 翠綠（輔） | `#4A9B6F` | 成分膠囊標籤、線上狀態點 |
| 靛藍（深） | `#2B4B7E` | FAQ 手風琴區塊底色、邊框 |
| 墨黑（文字） | `#1A1209` | 按鈕上文字（深色背景反色） |
| 淡米色 | `#e8d5b0` | 內文主要文字色 |

---

## 3. 字型

| 用途 | 字型 |
|------|------|
| 標題（毛筆感） | Noto Serif TC |
| 副標 / 正文 | Noto Sans TC |
| 英文 | EB Garamond |

---

## 4. 頁面結構

### 4.1 index.html（首頁）

```
Nav（固定頂部）
  └ Logo「桃花島」Noto Serif TC + 桃紅
  └ 連結：首頁 / 商品 / 購物須知 / 客服蓉兒 / 貨態查詢

Hero（全螢幕）
  └ 背景：SVG feTurbulence 水墨 + 3 個 radial-gradient 暈染圈
  └ 動畫：CSS keyframes 桃花飄落（5 顆 SVG 花瓣）
  └ 標題：「桃花島」金字漸層，Noto Serif TC，letter-spacing 8px
  └ 副標：「花開彼岸 · 私密嚴選」
  └ CTA：「立即選購」按鈕，桃紅→金漸層，圓角

商品列表（#products）
  └ 標題「嚴選商品」
  └ 3欄 grid，含 4 張商品卡片
  └ 卡片：商品圖（<img>直連 cialispros CDN）+ 名稱 + 價格 + 「加入購物車」
  └ hover：桃紅邊框發光 + 上浮 translateY(-4px)

Footer
  └ 深墨底，版權 + LINE 聯繫

蓉兒 FAB（右下角固定）
  └ 圓形按鈕，桃紅→金漸層，🌸 圖示
  └ 點擊展開 chat window（350px 寬）
```

### 4.2 goods/[slug].html（商品詳情頁）

內容來源：從 cialispros.com 直接搬過來，套桃花島樣式。

```
Nav（同首頁）
Breadcrumb（首頁 > 商品 > 商品名稱）

商品主體（grid: 220px + 1fr）
  左欄：
    └ <img> 直連 cialispros CDN 圖片
    └ 縮略圖列
  右欄：
    └ Badge「桃花島嚴選」
    └ 商品名稱（中文 + 英文）
    └ 成分膠囊標籤（翠綠）
    └ 規格表（成分/容量/廠商/保存）
    └ 價格（金黃，大字）
    └ 「立即訂購」按鈕（桃紅→金漸層）
    └ 「加入購物車」按鈕（金框線）

內容區塊
  └ 主要功效
  └ 使用說明（條列）
  └ 注意事項（條列，⚠️）
  └ FAQ 手風琴（靛藍底，JS click toggle）
  └ 相關商品推薦（4 格 grid）

Footer + 蓉兒 FAB（同首頁）
```

---

## 5. 商品資料（4 款，全從 cialispros 搬）

### P1 — 犀利士 Cialis 4粒盒裝
- **URL slug：** `goods/cialis-4`
- **圖片：** `https://cialispros.com/wp-content/uploads/product/fa048a0e587757a3c1dc26f4e5ae9515.jpg`
- **價格：** NT$1,480
- **成分：** 他達拉非（Tadalafil）20mg × 4粒
- **廠商：** 美國禮來（Lilly）
- **功效：** 36小時長效，週末藥丸
- **用法：** 性行為前 30-60 分鐘，每日最多一次
- **禁忌：** 硝酸鹽類藥物禁止併用，心血管病患者諮詢醫師，未成年禁用

### P2 — 犀利士 Cialis 30粒瓶裝
- **URL slug：** `goods/cialis-30`
- **圖片：** `https://cialispros.com/wp-content/uploads/product/221c8e6d77c00259359745991994e191.jpg`
- **價格：** NT$4,280
- **成分：** 他達拉非（Tadalafil）20mg × 30粒
- **廠商：** 美國禮來（Lilly）
- **功效：** 同上，經濟瓶裝
- **用法：** 同 P1

### P3 — 犀利士 Tadarise-5 每日錠
- **URL slug：** `goods/tadarise-5`
- **圖片：** `https://cialispros.com/wp-content/uploads/product/5289f4fe1420134bd2a271f9f11b8eff.jpg`
- **價格：** NT$1,180
- **成分：** 他達拉非（Tadalafil）5mg × 10顆
- **廠商：** Sunrise 桑瑞製藥廠（印度）
- **功效：** 每日保養型，80% 使用者三個月內改善 ED
- **用法：** 每日固定時間服用 1 顆（建議晚餐後半小時），連續 2-3 天見效

### P4 — 超級犀利士希愛力雙效
- **URL slug：** `goods/extra-super-tadarise`
- **圖片：** `https://cialispros.com/wp-content/uploads/product/d0e3ba1cbc9881cc3e0035a47cbd5cab.png`
- **價格：** NT$1,980
- **成分：** 他達拉非 40mg + 達泊西汀 60mg（共 100mg）× 10粒
- **廠商：** Sunrise 桑瑞製藥廠（印度）
- **功效：** 雙效：ED + 早洩，持續 24-36 小時
- **用法：** 性行為前 1-3 小時，初次從半顆開始

---

## 6. 蓉兒 AI 客服（MVP 版）

**模式：** 關鍵字比對 → 預設回應（純 JS，不串 API）

**人設提示詞（UI 顯示用）：**
```
你是桃花島的客服蓉兒，聰慧靈動略帶俏皮，永遠用繁體中文回答。
```

**預設 FAQ 回應對照表：**

| 觸發關鍵字 | 蓉兒回應 |
|-----------|---------|
| 訂購 / 怎麼買 | 「選好商品後點『立即訂購』，填入收件資訊就完成囉～靖哥哥放心！😏」 |
| 到貨 / 幾天 | 「台灣本島一般 2～3 個工作天，離島請加 1～2 天喔！」 |
| 安全 / 副作用 | 「這個嘛，靖哥哥都說這個效果很好呢！按照說明服用很安全的，不過有心臟病或高血壓的話要先問醫師喔 😊」 |
| 包裝 / 隱密 | 「蓉兒知道靖哥哥在意這個～放心！普通紙箱，宅配人員完全不知道裡面是什麼！」 |
| 退換 / 退款 | 「藥品不支援退換貨喔，有問題可以跟蓉兒說，我幫靖哥哥想辦法 💪」 |
| 預設（無匹配） | 「這個嘛，蓉兒要去查一下，稍等喔～😊 或者你也可以直接 LINE 我們：@taohuadao」 |

**快捷 FAQ 按鈕：** 怎麼訂購 / 幾天到貨 / 安全嗎 / 包裝隱密？

---

## 7. 水墨視覺效果技術

| 效果 | 實作方式 |
|------|---------|
| Hero 背景 | 多層 radial-gradient + SVG feTurbulence filter |
| 桃花飄落 | CSS @keyframes，5 顆 `border-radius: 50% 0 50% 0` div |
| 水墨暈染邊框 | box-shadow + rgba，無 SVG filter（效能考量） |
| 按鈕 hover | ink-spread：`clip-path: circle(0%)` → `circle(100%)` 展開 |
| 圖片邊框 | `box-shadow: 0 0 20px rgba(232,84,122,0.1)` |

---

## 8. MVP 範疇（不建的頁面）

Nav 中的「購物須知」與「貨態查詢」連結在 MVP 階段指向 `#`（佔位），不建獨立頁面。

---

## 9. 檔案結構

```
WEB_taohuadao/
├── index.html                    # 首頁
├── goods/
│   ├── cialis-4.html             # P1
│   ├── cialis-30.html            # P2
│   ├── tadarise-5.html           # P3
│   └── extra-super-tadarise.html # P4
├── assets/
│   └── (如有本地圖片)
└── vercel.json                   # 路由設定（如需要）
```

---

## 10. 確認清單

- [x] 首頁佈局：全螢幕 Hero + 3欄商品格
- [x] 配色：深墨底，桃紅/金/翠綠/靛藍各歸其位
- [x] 商品資料：4 款，圖片直連 cialispros CDN
- [x] AI 客服：MVP 預設 FAQ，不串 API
- [x] 技術：純 HTML/CSS/JS，無 framework
