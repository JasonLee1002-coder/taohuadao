// 桃花島 — Perchance 全站插圖生成腳本 v3（升級版提示詞）
// 使用方法：F12 → Console → 先打 allow pasting → Enter → 貼此腳本 → Enter
// 共 14 張圖，全程約 20 分鐘

const SCENES = [

  // ══════════════════════════════════════════════════════════
  // 1. 首頁 Hero — 猛男 + 三女精疲力盡
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-hero.jpg", delay: 45000,
    prompt: "RAW photo, Sony A7R V, 35mm f/2.0 wide angle, hyperrealistic 8k ultra-detailed, award-winning intimate photography, cinematic wide shot, one confident extremely muscular bare-chested asian man in his 30s sitting upright on king-size bed, powerful physique with defined abs and broad shoulders, wearing only black briefs, surrounded by three beautiful nude real asian women in their 20s — first woman lying across his lap face up, eyes closed in blissful exhaustion, lips slightly parted, hair fanning across his thigh; second woman with head resting on his chest clinging to his arm, satisfied serene smile, bare body curled against him; third woman sitting behind him leaning against his back with arms draped over his shoulders, eyes half-closed, lazy sensual expression; all three women with flawless natural asian skin, slim toned bodies with natural curves, disheveled hair, white silk and satin sheets tangled around their limbs, warm amber candlelight casting golden glow across skin, luxury penthouse bedroom with city lights visible through floor-to-ceiling windows, depth of field bokeh background, photorealistic skin texture with natural pores and warmth, cinematic color grading, deeply content post-intimacy atmosphere",
    negative: "anime, cartoon, CGI, illustration, painting, drawing, ugly, deformed, blurry, low quality, extra limbs, bad anatomy, missing limbs, watermark, text, logo"
  },

  // ══════════════════════════════════════════════════════════
  // 2. 首頁品牌氛圍插圖 — 美女仰視鏡頭
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-brand.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 50mm f/1.2 lens, hyperrealistic 8k, fine art boudoir photography, Playboy editorial style, beautiful nude real asian woman in her mid-20s, slim toned body with soft natural curves, lying on white silk sheets photographed directly from above bird's eye view, gazing directly up into the camera lens with irresistibly seductive dark eyes, heavy-lidded gaze full of invitation and desire, soft lips slightly parted showing a hint of teeth, one hand raised delicately near her lips with fingertip touching lower lip, long natural black hair spread around her head like a dark halo on white pillow, flawless luminous asian skin with warm honey undertones glowing under diffused morning light, sheer white gauze curtain filtering golden sunlight creating soft dreamy rays, photorealistic skin pores and texture, natural subtle makeup, elegant collarbone and bare shoulders, intimate atmosphere of seduction and surrender",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, blurry, clothed, cold lighting, harsh flash, watermark"
  },

  // ══════════════════════════════════════════════════════════
  // 3. 犀利士 4粒 — 主場景：依偎男胸
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-cialis4.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 85mm f/1.4 portrait lens, hyperrealistic 8k, award-winning intimate couple photography, beautiful real asian woman in her 20s with slim body and natural curves pressing her nude body against muscular asian man's bare chest, her cheek resting softly against his pectoral muscle, eyes closed in pure bliss, lips curved in a small satisfied smile showing she has been completely fulfilled, one delicate hand splayed flat on his chest feeling his heartbeat, bare shoulder and arm visible, natural skin glowing with warmth, man's muscular arm wrapped protectively around her bare back pulling her close, white linen sheets slightly tangled around them, warm golden hour sunlight streaming through bedroom window casting honey-toned light across their skin, photorealistic skin texture with natural imperfections, soft bokeh background of luxury bedroom, tender intimate post-intimacy moment, color graded with warm amber tones",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, fully clothed, cold clinical lighting, watermark, text"
  },

  // ══════════════════════════════════════════════════════════
  // 4. 犀利士 4粒 — 行間插圖：裸肩仰頭
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-cialis4-b.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning boudoir photography, dramatic portrait of beautiful real asian woman in her 20s, slim elegant body, photographed from behind and slightly to the side, head tilted dramatically back in ecstasy revealing her elegant neck and jawline, eyes closed with expression of overwhelming pleasure, lips parted in a breathless gasp, long black hair tumbling down her bare back, bare skin of neck shoulders and upper back visible glowing with warm light, one hand reaching up to touch her own hair, dramatic rim lighting from behind creating luminous halo effect on skin edges, deep shadows on front, luxury bedroom setting out of focus behind her, photorealistic skin texture, sensual and artistic composition, high contrast warm tones",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, watermark, text, fully clothed"
  },

  // ══════════════════════════════════════════════════════════
  // 5. 犀利士 30粒 — 主場景：滿足仰躺
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-cialis30.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 85mm f/1.4 portrait lens, hyperrealistic 8k ultra-detailed, fine art boudoir photography, beautiful real asian nude woman in her late 20s, perfectly slim body with gentle natural curves, lying on her back on white silk sheets, photographed from a slightly elevated angle looking down, eyes closed with the most peaceful blissful expression — eyebrows slightly relaxed, corners of lips curved up in a soft satisfied smile of someone who has been thoroughly loved, head tilted slightly to one side, long natural black hair disheveled and spread across white pillow, bare shoulders and collarbones exposed above the sheets, morning sunlight streaming through sheer white curtains casting soft dappled patterns of light across her face and bare skin, skin luminous with post-intimacy warmth, photorealistic fine skin texture, natural beauty without heavy makeup, serene intimate atmosphere, warm cream and golden color palette",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold blue lighting, studio flash, watermark, clothed"
  },

  // ══════════════════════════════════════════════════════════
  // 6. 犀利士 30粒 — 行間插圖：側臥望窗
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-cialis30-b.jpg", delay: 45000,
    prompt: "RAW photo, Sony A7R V, 85mm f/1.4, hyperrealistic 8k, lifestyle boudoir photography, beautiful real asian nude woman in her 20s lying on her side facing camera, slim body with natural waist and gentle hip curve, white silk sheet loosely draped over lower body and hip, upper body fully exposed, face in three-quarter profile looking past the camera toward a bright window with soft faraway dreamy expression, eyes slightly glazed with contentment, lips softly parted in quiet satisfied breath, tousled natural black hair falling across one cheek, soft morning light from window illuminating her face and bare chest and stomach with warm directional glow, skin with natural warmth and luminosity, photorealistic skin pores and texture, shallow depth of field with luxury bedroom blurred in background, intimate morning after atmosphere",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, watermark, text, cold lighting"
  },

  // ══════════════════════════════════════════════════════════
  // 7. 每日錠 Tadarise-5 — 主場景：男從後擁抱
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-tadarise5.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning intimate couple portrait photography, muscular bare-chested asian man in his 30s with defined physique standing behind beautiful nude real asian woman in her 20s, his powerful arms wrapped around her slim waist pulling her back firmly against his chest, both in dim luxury bedroom lit by warm amber bedside lamp, the woman's face in three-quarter profile as she turns her head back over her shoulder to look up at him with the most alluring seductive half-lidded gaze — dark eyes heavy with desire and satisfaction, soft smile playing at the corners of her lips as if sharing a secret, slim toned body with natural curves, one of her hands resting on top of his forearm, skin of both subjects glowing warmly in lamplight, disheveled hair, photorealistic skin texture, intimate atmosphere of desire and possession",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold lighting, watermark, text, fully clothed"
  },

  // ══════════════════════════════════════════════════════════
  // 8. 每日錠 Tadarise-5 — 行間插圖：美女側躺對視
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-tadarise5-b.jpg", delay: 45000,
    prompt: "RAW photo, Sony A7R V, 85mm f/1.2 lens, hyperrealistic 8k, intimate portrait photography, beautiful nude real asian woman in her 20s lying on her side directly facing camera, slim body with natural feminine curves, upper body fully exposed resting on white silk pillow, meeting the camera with an intensely direct inviting gaze — dark eyes full of open desire and invitation, lips slightly parted with a subtle knowing smile, natural black hair loose and tousled framing her face, strong muscular man's hand visible entering frame from right side resting possessively on the curve of her hip and waist, warm low side lighting from bedside lamp creating dramatic shadows and highlights that emphasize the curves of her body, photorealistic skin texture, luxury bedroom setting blurred in background, color graded warm amber tones, intimate seductive atmosphere",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold lighting, watermark, text"
  },

  // ══════════════════════════════════════════════════════════
  // 9. 超級犀利士雙效 — 主場景：趴臥回頭媚眼
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-extrasuper.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 85mm f/1.4 lens, hyperrealistic 8k ultra-detailed, award-winning boudoir photography, Playboy editorial quality, beautiful nude real asian woman in her 20s lying fully face down on white satin sheets, slim perfectly toned body, bare back and buttocks and long legs fully exposed and visible, slowly turning head to look directly into camera over her shoulder with the most impossibly seductive expression — dark eyes heavy-lidded and half-closed, deeply inviting and knowing gaze that says everything without words, corner of lips curved in a lazy private smile, one arm bent with hand near her face, long natural black hair partially obscuring one side of her face in a disheveled tousled way, warm amber backlight raking across her bare back from behind creating dramatic highlights along spine and shoulder blades and emphasizing the curve of buttocks, deep warm shadows filling the other side, photorealistic skin texture with natural pores and warmth, white satin sheets with subtle wrinkles around her body, luxury bedroom blurred background, color graded warm amber and shadow tones",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, clothed, cold lighting, studio flash, watermark, text, bad anatomy"
  },

  // ══════════════════════════════════════════════════════════
  // 10. 超級犀利士雙效 — 行間插圖：下半身絲緞特寫
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-extrasuper-b.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 100mm f/2.8 macro lens, hyperrealistic 8k, fine art boudoir photography, artistic close-up shot of beautiful real asian woman's bare legs and lower body, slim toned legs with natural skin warmth, white silk satin sheets loosely draped in artistic folds across the upper thigh partially concealing and partially revealing, soft warm candlelight from multiple candles creating golden flickering illumination that catches the sheen of the silk and the luminosity of the skin, dramatic contrast between light and shadow emphasizing the sensual curves, shallow depth of field with beautifully blurred background, one candle with soft flame visible in background bokeh, photorealistic skin texture with natural smoothness, artistic and tasteful luxury boudoir composition, warm amber and cream color palette, fine art photography quality",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold lighting, watermark, text, explicit genitalia visible"
  },

  // ══════════════════════════════════════════════════════════
  // 11. 極致愉悅油 — 主場景：猛男 + 雙女依偎
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-ultimate.jpg", delay: 45000,
    prompt: "RAW photo, Sony A7R V, 35mm f/2.0, hyperrealistic 8k ultra-detailed, award-winning intimate photography, cinematic wide shot, one extremely handsome muscular bare-chested asian man in his 30s with powerful physique lying in center of king-size bed, both arms around two beautiful nude real asian women in their 20s — the woman on his right side nuzzling her face into the curve of his neck with eyes closed in pure bliss, one arm draped across his chest, slim body pressed against his side; the woman on his left side resting her cheek on his chest looking up at him with adoring half-lidded eyes, slim fingers tracing along his collarbone; all three figures with skin glowing warmly under dim amber bedside lighting, white silk sheets tangled across lower bodies, luxury penthouse bedroom with large windows showing blurred city light bokeh behind them, photorealistic skin texture and natural warmth for all three subjects, deeply satisfied post-intimacy contentment on all faces, cinematic color graded warm tones",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold lighting, watermark, text, bad anatomy, extra limbs"
  },

  // ══════════════════════════════════════════════════════════
  // 12. 極致愉悅油 — 行間插圖：兩女並躺
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-ultimate-b.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 85mm f/1.4 lens, hyperrealistic 8k, intimate portrait photography, two beautiful nude real asian women in their 20s lying close together on white silk sheets, both slim toned bodies with natural curves pressed together, the woman facing camera looking directly into the lens with heavy-lidded seductive eyes and a slow satisfied smile — her gaze direct and intimate as if sharing the memory of something deeply pleasurable; second woman behind her with eyes closed and a blissful smile, cheek resting on first woman's bare shoulder, one arm draped over her, natural black hair of both women tousled and disheveled, warm amber candlelight illuminating both figures from the side creating beautiful golden skin tones and soft shadows, photorealistic skin texture and natural warmth, intimate boudoir atmosphere, shallow depth of field, luxury bedroom",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold lighting, watermark, text"
  },

  // ══════════════════════════════════════════════════════════
  // 13. 藥物機制區插圖 — 鎖骨肩頸近景
  // ══════════════════════════════════════════════════════════
  {
    filename: "mech-dual.jpg", delay: 45000,
    prompt: "RAW photo, Canon EOS R5, 100mm f/2.8 macro lens, hyperrealistic 8k, fine art beauty photography, intimate close-up artistic shot of beautiful real asian woman's bare collarbone and neck and shoulder area, flawless luminous skin with warm natural honey undertones, elegant bone structure with beautiful collarbone definition, one delicate hand resting softly against her own bare chest near the collarbone, head slightly tilted creating elegant neck line, chin and lower jaw visible at top of frame, long dark hair falling across one shoulder, soft directional warm light from one side creating gentle highlight and shadow that emphasizes the sculptural beauty of her skin and bone structure, photorealistic fine skin texture with natural pores, shallow depth of field with beautifully blurred neutral background, fine art beauty photography quality, warm cream and amber tones",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, cold lighting, watermark, text, face fully visible"
  },

  // ══════════════════════════════════════════════════════════
  // 14. 通用氛圍備用 — 美女剪影對城市夜景
  // ══════════════════════════════════════════════════════════
  {
    filename: "scene-ambient.jpg", delay: 45000,
    prompt: "RAW photo, Sony A7R V, 35mm f/1.4 lens, hyperrealistic 8k, cinematic photography, beautiful real asian nude woman in her 20s standing alone at large floor-to-ceiling window of luxury high-rise penthouse, photographed from behind at medium distance, slim elegant body with natural feminine curves fully silhouetted against the blazing golden light of city skyline at dusk, her outline perfectly defined by the warm backlight — curve of bare shoulders, waist, hips, long legs, one hand raised touching the glass, head slightly bowed with hair falling forward creating a cascade of dark strands against the light, the city outside ablaze with thousands of amber and gold lights reflected in the glass, mysterious and deeply sensual atmosphere, cool blue room interior contrasting dramatically with warm golden exterior light, photorealistic quality, cinematic color grading with strong blue-gold contrast, mood of solitude and aftermath",
    negative: "anime, cartoon, CGI, illustration, ugly, deformed, daytime, bright room, watermark, text, clothed"
  },

];

// ── 下載函式 ──────────────────────────────────────────
function downloadImage(url, filename) {
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  console.log('✅ 已下載：' + filename);
}

// ── 找 iframe ─────────────────────────────────────────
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

// ── 等待圖片出現 ──────────────────────────────────────
async function waitForImage(doc, timeoutMs = 120000) {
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

// ── 填寫並生成 ────────────────────────────────────────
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
    console.log('  ✍️ Prompt 已填入（' + scene.prompt.length + ' 字元）');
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
  if (genBtn) { genBtn.click(); console.log('  🎨 已點擊生成...'); }
  else console.warn('  ⚠️ 找不到生成按鈕，請手動點');
}

// ── 主流程 ────────────────────────────────────────────
async function runAll() {
  console.log('🌸 桃花島全站插圖 v3 開始（共 ' + SCENES.length + ' 張）...');
  console.log('📏 升級版提示詞：每張平均 ' + Math.round(SCENES.reduce((a,s)=>a+s.prompt.length,0)/SCENES.length) + ' 字元');
  const doc = getIframeDoc();
  console.log('📄 使用文件：' + (doc === document ? 'main' : 'iframe'));

  for (let i = 0; i < SCENES.length; i++) {
    const scene = SCENES[i];
    console.log('\n[' + (i+1) + '/' + SCENES.length + '] 生成：' + scene.filename);
    await fillAndGenerate(doc, scene);
    console.log('  ⏳ 等待生圖完成（最多2分鐘）...');
    const imgSrc = await waitForImage(doc, 120000);
    if (imgSrc) {
      downloadImage(imgSrc, scene.filename);
    } else {
      console.warn('  ⚠️ ' + scene.filename + ' 超時未偵測到圖片，跳過');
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
