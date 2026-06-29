// 桃花島 — Perchance 自動生圖 Console Script
// 使用方法：在 Perchance 頁面按 F12 → Console → 貼上全部 → Enter
// 圖片會自動下載到你的「下載」資料夾，每張間隔 45 秒

const SCENES = [
  { filename: "scene-hero.jpg",       delay: 45000,
    prompt: "RAW photo, hyperrealistic, 8k, muscular handsome asian man wearing black briefs standing confidently center, surrounded by 3 beautiful real asian women lying exhausted on white silk sheets, natural skin texture, disheveled hair, satisfied expressions, luxury bedroom, cinematic warm lighting",
    negative: "anime, cartoon, illustration, CGI, ugly, deformed, drawing" },

  { filename: "scene-cialis4.jpg",    delay: 45000,
    prompt: "RAW photo, hyperrealistic, beautiful nude asian woman hugging muscular asian man's bare chest, head resting on shoulder, satisfied smile, natural makeup, messy white sheets, golden hour lighting, photorealistic skin",
    negative: "anime, cartoon, illustration, CGI, ugly, deformed, plastic skin" },

  { filename: "scene-cialis30.jpg",   delay: 45000,
    prompt: "RAW photo, hyperrealistic, beautiful real asian woman lying on white silk sheets, eyes gently closed, blissful satisfied smile, natural hair spread on pillow, soft morning sunlight, glowing natural skin",
    negative: "anime, cartoon, CGI, plastic, ugly, deformed, illustration" },

  { filename: "scene-tadarise5.jpg",  delay: 45000,
    prompt: "RAW photo, photorealistic, muscular asian man's strong arms embracing beautiful nude asian woman from behind, woman looking back over shoulder with seductive eyes, lazy alluring expression, natural lighting, luxury bedroom",
    negative: "anime, cartoon, illustration, CGI, ugly, deformed" },

  { filename: "scene-extrasuper.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic, beautiful nude asian woman lying face down on white satin sheets, turning head to look at camera with dreamy seductive eyes, disheveled natural hair, parted lips, soft warm backlighting, photorealistic skin",
    negative: "anime, cartoon, illustration, CGI, ugly, deformed, drawing" },

  { filename: "scene-ultimate.jpg",   delay: 45000,
    prompt: "RAW photo, hyperrealistic, cinematic, confident muscular asian man center, two beautiful nude asian women leaning against him from both sides, all three satisfied relaxed expressions, natural skin, luxury bedroom, dim warm lighting",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed" },
];

function downloadImage(url, filename) {
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  console.log(`✅ 已下載：${filename}`);
}

function getIframeDoc() {
  // Try to find the generator iframe
  const iframes = document.querySelectorAll('iframe');
  for (const f of iframes) {
    try {
      const doc = f.contentDocument || f.contentWindow.document;
      if (doc && doc.body && doc.body.innerHTML.length > 100) return doc;
    } catch(e) {}
  }
  return document;
}

async function waitForImage(doc, timeoutMs = 60000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    await new Promise(r => setTimeout(r, 2000));
    // Look for generated image
    const imgs = doc.querySelectorAll('img');
    for (const img of imgs) {
      const src = img.src || img.getAttribute('src') || '';
      if (src.startsWith('data:image') && src.length > 1000) return src;
      if (src.includes('blob:')) return src;
    }
    // Also check canvas
    const canvases = doc.querySelectorAll('canvas');
    for (const c of canvases) {
      if (c.width > 100) {
        try { return c.toDataURL('image/jpeg', 0.95); } catch(e) {}
      }
    }
  }
  return null;
}

async function fillAndGenerate(doc, scene) {
  // Find prompt textarea/input
  const inputs = doc.querySelectorAll('textarea, input[type=text]');
  let promptEl = null, negEl = null;

  for (const el of inputs) {
    const ph = el.placeholder || '';
    if (!promptEl && (ph.toLowerCase().includes('prompt') || ph.toLowerCase().includes('describe') || ph === '')) {
      promptEl = el;
    } else if (!negEl && (ph.toLowerCase().includes('negative') || ph.toLowerCase().includes('avoid'))) {
      negEl = el;
    }
  }

  if (!promptEl && inputs.length > 0) promptEl = inputs[0];

  if (promptEl) {
    promptEl.focus();
    promptEl.value = scene.prompt;
    promptEl.dispatchEvent(new Event('input', { bubbles: true }));
    promptEl.dispatchEvent(new Event('change', { bubbles: true }));
  }

  if (negEl) {
    negEl.value = scene.negative;
    negEl.dispatchEvent(new Event('input', { bubbles: true }));
  }

  // Find generate button
  const allBtns = doc.querySelectorAll('button, input[type=submit], [onclick]');
  let genBtn = null;
  for (const btn of allBtns) {
    const t = (btn.textContent || btn.value || '').toLowerCase();
    if (t.includes('generate') || t.includes('create') || t.includes('make') || t.includes('生成') || t.includes('render')) {
      genBtn = btn;
      break;
    }
  }

  if (genBtn) {
    genBtn.click();
    console.log(`  🎨 已點擊生成...`);
  } else {
    console.warn('  ⚠️ 找不到生成按鈕，請手動點');
  }
}

async function runAll() {
  console.log('🌸 桃花島自動生圖開始...');
  const doc = getIframeDoc();
  console.log(`📄 使用文件：${doc === document ? 'main' : 'iframe'}`);

  for (let i = 0; i < SCENES.length; i++) {
    const scene = SCENES[i];
    console.log(`\n[${i+1}/${SCENES.length}] 生成：${scene.filename}`);

    await fillAndGenerate(doc, scene);

    console.log(`  ⏳ 等待生圖完成（最多60秒）...`);
    const imgSrc = await waitForImage(doc, 60000);

    if (imgSrc) {
      downloadImage(imgSrc, scene.filename);
    } else {
      console.warn(`  ⚠️ ${scene.filename} 未偵測到圖片，跳過`);
    }

    if (i < SCENES.length - 1) {
      console.log(`  💤 等待 ${scene.delay/1000} 秒後繼續...`);
      await new Promise(r => setTimeout(r, scene.delay));
    }
  }

  console.log('\n✅ 全部完成！共 6 張圖已下載到你的下載資料夾');
  console.log('📁 請將圖片移到：C:\\Users\\JasonLee\\claude_code_projects\\WEB_taohuadao\\assets\\img\\');
}

runAll();
