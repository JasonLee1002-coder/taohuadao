// 桃花島 — Perchance 全站插圖生成腳本 v2
// 使用方法：F12 → Console → 先打 allow pasting → Enter → 貼此腳本 → Enter
// 共 14 張圖，自動下載到「下載」資料夾，全程約 20 分鐘

const SCENES = [

  // ── 首頁 Hero ──────────────────────────────────────────────
  {
    filename: "scene-hero.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic 8k, cinematic wide shot, one confident muscular bare-chested asian man sitting on king-size bed, three beautiful real asian women draped around him — one resting head on his chest eyes closed blissfully, one lying across his lap with satisfied smile, one leaning against his shoulder with half-closed eyes, white satin sheets tangled, warm amber candlelight, luxury penthouse bedroom, photorealistic skin texture, natural disheveled hair, deeply content exhausted expressions",
    negative: "anime, cartoon, CGI, ugly, deformed, blurry, illustration, painting, drawing, underwear showing, clothed, extra limbs"
  },

  // ── 首頁 / 品牌氛圍插圖 ──────────────────────────────────
  {
    filename: "scene-brand.jpg", delay: 45000,
    prompt: "RAW photo, artistic tasteful photography, beautiful real asian woman lying in white silk sheets, shot from above, eyes gazing up at camera with soft seductive longing expression, natural wavy hair spread on pillow like a halo, one hand resting near her lips, warm honeyed light through gauze curtains, photorealistic glowing skin, soft bokeh background, intimate boudoir atmosphere",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, explicit nudity, harsh lighting"
  },

  // ── 犀利士 4粒 — 主場景 ──────────────────────────────────
  {
    filename: "scene-cialis4.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic, beautiful real asian woman pressed against muscular man's bare chest, her eyes closed in bliss, parted lips with faint smile, one hand resting on his chest feeling his heartbeat, soft warm golden hour light through bedroom window, white linen sheets slightly undone, close intimate portrait shot, photorealistic skin with natural imperfections, tender post-intimacy atmosphere",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, fully clothed, cold lighting"
  },

  // ── 犀利士 4粒 — 氛圍插圖 ──────────────────────────────
  {
    filename: "scene-cialis4-b.jpg", delay: 45000,
    prompt: "RAW photo, artistic, beautiful asian woman's bare shoulder and neck photographed from behind, her head tilted back with expression of pure pleasure, long dark hair cascading down, warm backlight creating golden halo, soft focus luxury bedroom background, skin luminous and natural, sensual and tasteful composition",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, explicit"
  },

  // ── 犀利士 30粒 — 主場景 ──────────────────────────────────
  {
    filename: "scene-cialis30.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic, beautiful real asian woman lying on white silk sheets, deeply satisfied expression with eyes closed, parted lips, disheveled natural hair spread across pillow, bare shoulder visible, morning light streaming through sheer curtains casting soft patterns on her skin, peaceful blissful contentment, intimate photography, photorealistic skin texture",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, harsh lighting, studio background"
  },

  // ── 犀利士 30粒 — 氛圍插圖 ──────────────────────────────
  {
    filename: "scene-cialis30-b.jpg", delay: 45000,
    prompt: "RAW photo, beautiful real asian woman in bed, shot from the side, her body partially covered by white sheet, looking toward window with dreamy faraway expression, soft morning light, tousled hair, lips slightly parted, skin glowing with warmth, photorealistic, intimate lifestyle photography",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration"
  },

  // ── 每日錠 Tadarise-5 — 主場景 ────────────────────────────
  {
    filename: "scene-tadarise5.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic, muscular asian man embracing beautiful real asian woman from behind in dim bedroom, his strong arms wrapped around her waist, woman turning head back over shoulder with seductive half-lidded gaze and alluring smile, her bare skin luminous under warm lamplight, both relaxed and satisfied, luxury bedroom setting, intimate couple photography",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, cold clinical lighting"
  },

  // ── 每日錠 Tadarise-5 — 氛圍插圖 ────────────────────────
  {
    filename: "scene-tadarise5-b.jpg", delay: 45000,
    prompt: "RAW photo, artistic couple photography, beautiful real asian woman lying on her side facing camera, eyes meeting lens with deep inviting gaze, man's hand gently resting on her hip visible at frame edge, soft warm side lighting, white sheets, intimate atmosphere, photorealistic skin",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration"
  },

  // ── 超級犀利士雙效 — 主場景 ──────────────────────────────
  {
    filename: "scene-extrasuper.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic, beautiful real asian woman lying face down on white satin sheets, bare back visible, slowly turning head to look directly at camera with impossibly seductive eyes — heavy-lidded, inviting, a hint of smile at the corner of her lips, long natural hair partially covering face, warm amber backlight tracing her silhouette, intimate boudoir photography, photorealistic skin",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, cold lighting, studio flash"
  },

  // ── 超級犀利士雙效 — 氛圍插圖 ──────────────────────────
  {
    filename: "scene-extrasuper-b.jpg", delay: 45000,
    prompt: "RAW photo, artistic, beautiful real asian woman's legs and lower body draped in white silk sheets, sensual and artistic composition, warm candlelight, luxury bedroom, photorealistic skin texture, tasteful boudoir style",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, explicit, harsh"
  },

  // ── 極致愉悅油 Ultimate — 主場景 ─────────────────────────
  {
    filename: "scene-ultimate.jpg", delay: 45000,
    prompt: "RAW photo, hyperrealistic, cinematic wide shot, confident muscular bare-chested asian man lying center on king bed, two beautiful real asian women leaning against him from both sides — one nuzzling his neck with closed eyes and satisfied smile, one resting cheek on his chest looking up at him adoringly, all three with deeply content relaxed expressions, warm dim amber lighting, tangled white sheets, luxury penthouse, photorealistic natural skin",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, explicit genitals, cold lighting"
  },

  // ── 極致愉悅油 Ultimate — 氛圍插圖 ─────────────────────
  {
    filename: "scene-ultimate-b.jpg", delay: 45000,
    prompt: "RAW photo, artistic photography, two beautiful real asian women lying close together on white silk sheets, one facing camera with half-smile and heavy-lidded eyes, one with eyes closed smiling, both with natural disheveled hair, skin glowing in warm candlelight, intimate boudoir, photorealistic, deeply satisfied expressions",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration"
  },

  // ── 藥物機制插圖（全通用）────────────────────────────────
  {
    filename: "mech-dual.jpg", delay: 45000,
    prompt: "RAW photo, artistic close-up, beautiful real asian woman's bare collarbone and shoulder with elegant hand resting gently, soft focus, warm golden light creating beautiful skin luminosity, intimate tasteful photography, professional beauty photography style, photorealistic",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration, explicit, face visible, hair"
  },

  // ── 通用頁尾氛圍圖 ───────────────────────────────────────
  {
    filename: "scene-ambient.jpg", delay: 45000,
    prompt: "RAW photo, fine art photography, beautiful real asian woman's silhouette against large window with evening city view behind, backlit by warm golden sunset, bare shoulders, head slightly bowed with hair falling forward, mysterious and sensual atmosphere, photorealistic, cinematic",
    negative: "anime, cartoon, CGI, ugly, deformed, illustration"
  },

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
  const iframes = document.querySelectorAll('iframe');
  for (const f of iframes) {
    try {
      const doc = f.contentDocument || f.contentWindow.document;
      if (doc && doc.body && doc.body.innerHTML.length > 100) return doc;
    } catch(e) {}
  }
  return document;
}

async function waitForImage(doc, timeoutMs = 90000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    await new Promise(r => setTimeout(r, 2000));
    const imgs = doc.querySelectorAll('img');
    for (const img of imgs) {
      const src = img.src || img.getAttribute('src') || '';
      if (src.startsWith('data:image') && src.length > 1000) return src;
      if (src.includes('blob:')) return src;
    }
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
  const inputs = doc.querySelectorAll('textarea, input[type=text]');
  let promptEl = null, negEl = null;
  for (const el of inputs) {
    const ph = (el.placeholder || '').toLowerCase();
    if (!promptEl && (ph.includes('prompt') || ph.includes('describe') || ph === '')) promptEl = el;
    else if (!negEl && (ph.includes('negative') || ph.includes('avoid'))) negEl = el;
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
  const allBtns = doc.querySelectorAll('button, input[type=submit], [onclick]');
  let genBtn = null;
  for (const btn of allBtns) {
    const t = (btn.textContent || btn.value || '').toLowerCase();
    if (t.includes('generate') || t.includes('create') || t.includes('make') || t.includes('生成') || t.includes('render')) {
      genBtn = btn; break;
    }
  }
  if (genBtn) { genBtn.click(); console.log(`  🎨 已點擊生成...`); }
  else console.warn('  ⚠️ 找不到生成按鈕，請手動點');
}

async function runAll() {
  console.log('🌸 桃花島全站插圖生成開始（共 ' + SCENES.length + ' 張）...');
  const doc = getIframeDoc();
  console.log('📄 使用文件：' + (doc === document ? 'main' : 'iframe'));

  for (let i = 0; i < SCENES.length; i++) {
    const scene = SCENES[i];
    console.log('\n[' + (i+1) + '/' + SCENES.length + '] 生成：' + scene.filename);
    await fillAndGenerate(doc, scene);
    console.log('  ⏳ 等待生圖完成（最多90秒）...');
    const imgSrc = await waitForImage(doc, 90000);
    if (imgSrc) {
      downloadImage(imgSrc, scene.filename);
    } else {
      console.warn('  ⚠️ ' + scene.filename + ' 未偵測到圖片，跳過');
    }
    if (i < SCENES.length - 1) {
      console.log('  💤 等待 ' + (scene.delay/1000) + ' 秒後繼續...');
      await new Promise(r => setTimeout(r, scene.delay));
    }
  }

  console.log('\n✅ 全部完成！共 ' + SCENES.length + ' 張圖已下載到你的下載資料夾');
  console.log('📁 請將圖片移到：C:\\Users\\JasonLee\\claude_code_projects\\WEB_taohuadao\\assets\\img\\');
}

runAll();
