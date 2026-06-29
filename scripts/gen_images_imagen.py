"""
桃花島 — 全站插圖自動生成腳本
使用 Google Imagen 4.0 API 生成 14 張場景圖

使用前：
  1. 取得 API Key：https://aistudio.google.com/apikey
  2. 設定環境變數（選一）：
       set GEMINI_API_KEY=你的key         ← Windows CMD
       $env:GEMINI_API_KEY="你的key"      ← PowerShell
  3. 執行：python scripts/gen_images_imagen.py
"""

import os
import sys
import time
from pathlib import Path

try:
    from google import genai
    from google.genai import types
except ImportError:
    print("❌ 請先安裝：pip install google-genai pillow")
    sys.exit(1)

# ── 輸出目錄 ─────────────────────────────────────────────────
OUTPUT_DIR = Path(r"C:\Users\JasonLee\claude_code_projects\WEB_taohuadao\assets\img")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ── API Key ──────────────────────────────────────────────────
API_KEY = os.environ.get("GEMINI_API_KEY", "")
if not API_KEY:
    print("❌ 請設定 GEMINI_API_KEY 環境變數")
    print("   取得 Key：https://aistudio.google.com/apikey")
    print("   設定方式：set GEMINI_API_KEY=你的key")
    sys.exit(1)

# ── 14 張場景定義 ──────────────────────────────────────────
SCENES = [
    {
        "filename": "scene-hero.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 35mm f/2.0 wide angle, hyperrealistic 8k ultra-detailed, "
            "award-winning intimate photography, cinematic wide shot, one confident extremely muscular "
            "bare-chested asian man in his 30s sitting upright on king-size bed, powerful physique with "
            "defined abs and broad shoulders, wearing only black briefs, surrounded by three beautiful "
            "nude real asian women in their 20s — first woman lying across his lap face up, eyes closed "
            "in blissful exhaustion, lips slightly parted, hair fanning across his thigh; second woman "
            "with head resting on his chest clinging to his arm, satisfied serene smile, bare body "
            "curled against him; third woman sitting behind him leaning against his back with arms "
            "draped over his shoulders, eyes half-closed, lazy sensual expression; all three women with "
            "flawless natural asian skin, slim toned bodies with natural curves, disheveled hair, white "
            "silk and satin sheets tangled around their limbs, warm amber candlelight casting golden "
            "glow across skin, luxury penthouse bedroom with city lights visible through floor-to-ceiling "
            "windows, depth of field bokeh background, photorealistic skin texture with natural pores "
            "and warmth, cinematic color grading, deeply content post-intimacy atmosphere"
        ),
    },
    {
        "filename": "scene-brand.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 50mm f/1.2 lens, hyperrealistic 8k, fine art boudoir photography, "
            "Playboy editorial style, beautiful nude real asian woman in her mid-20s, slim toned body "
            "with soft natural curves, lying on white silk sheets photographed directly from above "
            "bird's eye view, gazing directly up into the camera lens with irresistibly seductive dark "
            "eyes, heavy-lidded gaze full of invitation and desire, soft lips slightly parted showing a "
            "hint of teeth, one hand raised delicately near her lips with fingertip touching lower lip, "
            "long natural black hair spread around her head like a dark halo on white pillow, flawless "
            "luminous asian skin with warm honey undertones glowing under diffused morning light, sheer "
            "white gauze curtain filtering golden sunlight creating soft dreamy rays, photorealistic skin "
            "pores and texture, natural subtle makeup, elegant collarbone and bare shoulders, intimate "
            "atmosphere of seduction and surrender"
        ),
    },
    {
        "filename": "scene-cialis4.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4 portrait lens, hyperrealistic 8k, award-winning "
            "intimate couple photography, beautiful real asian woman in her 20s with slim body and "
            "natural curves pressing her nude body against muscular asian man's bare chest, her cheek "
            "resting softly against his pectoral muscle, eyes closed in pure bliss, lips curved in a "
            "small satisfied smile showing she has been completely fulfilled, one delicate hand splayed "
            "flat on his chest feeling his heartbeat, bare shoulder and arm visible, natural skin "
            "glowing with warmth, man's muscular arm wrapped protectively around her bare back pulling "
            "her close, white linen sheets slightly tangled around them, warm golden hour sunlight "
            "streaming through bedroom window casting honey-toned light across their skin, photorealistic "
            "skin texture with natural imperfections, soft bokeh background of luxury bedroom, tender "
            "intimate post-intimacy moment, color graded with warm amber tones"
        ),
    },
    {
        "filename": "scene-cialis4-b.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning boudoir photography, "
            "dramatic portrait of beautiful real asian woman in her 20s, slim elegant body, photographed "
            "from behind and slightly to the side, head tilted dramatically back in ecstasy revealing "
            "her elegant neck and jawline, eyes closed with expression of overwhelming pleasure, lips "
            "parted in a breathless gasp, long black hair tumbling down her bare back, bare skin of "
            "neck shoulders and upper back visible glowing with warm light, one hand reaching up to "
            "touch her own hair, dramatic rim lighting from behind creating luminous halo effect on skin "
            "edges, deep shadows on front, luxury bedroom setting out of focus behind her, photorealistic "
            "skin texture, sensual and artistic composition, high contrast warm tones"
        ),
    },
    {
        "filename": "scene-cialis30.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4 portrait lens, hyperrealistic 8k ultra-detailed, "
            "fine art boudoir photography, beautiful real asian nude woman in her late 20s, perfectly "
            "slim body with gentle natural curves, lying on her back on white silk sheets, photographed "
            "from a slightly elevated angle looking down, eyes closed with the most peaceful blissful "
            "expression — eyebrows slightly relaxed, corners of lips curved up in a soft satisfied smile "
            "of someone who has been thoroughly loved, head tilted slightly to one side, long natural "
            "black hair disheveled and spread across white pillow, bare shoulders and collarbones exposed "
            "above the sheets, morning sunlight streaming through sheer white curtains casting soft "
            "dappled patterns of light across her face and bare skin, skin luminous with post-intimacy "
            "warmth, photorealistic fine skin texture, natural beauty without heavy makeup, serene "
            "intimate atmosphere, warm cream and golden color palette"
        ),
    },
    {
        "filename": "scene-cialis30-b.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 85mm f/1.4, hyperrealistic 8k, lifestyle boudoir photography, "
            "beautiful real asian nude woman in her 20s lying on her side facing camera, slim body with "
            "natural waist and gentle hip curve, white silk sheet loosely draped over lower body and "
            "hip, upper body fully exposed, face in three-quarter profile looking past the camera toward "
            "a bright window with soft faraway dreamy expression, eyes slightly glazed with contentment, "
            "lips softly parted in quiet satisfied breath, tousled natural black hair falling across one "
            "cheek, soft morning light from window illuminating her face and bare chest and stomach with "
            "warm directional glow, skin with natural warmth and luminosity, photorealistic skin pores "
            "and texture, shallow depth of field with luxury bedroom blurred in background, intimate "
            "morning after atmosphere"
        ),
    },
    {
        "filename": "scene-tadarise5.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning intimate couple "
            "portrait photography, muscular bare-chested asian man in his 30s with defined physique "
            "standing behind beautiful nude real asian woman in her 20s, his powerful arms wrapped "
            "around her slim waist pulling her back firmly against his chest, both in dim luxury bedroom "
            "lit by warm amber bedside lamp, the woman's face in three-quarter profile as she turns her "
            "head back over her shoulder to look up at him with the most alluring seductive half-lidded "
            "gaze — dark eyes heavy with desire and satisfaction, soft smile playing at the corners of "
            "her lips as if sharing a secret, slim toned body with natural curves, one of her hands "
            "resting on top of his forearm, skin of both subjects glowing warmly in lamplight, "
            "disheveled hair, photorealistic skin texture, intimate atmosphere of desire and possession"
        ),
    },
    {
        "filename": "scene-tadarise5-b.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 85mm f/1.2 lens, hyperrealistic 8k, intimate portrait photography, "
            "beautiful nude real asian woman in her 20s lying on her side directly facing camera, slim "
            "body with natural feminine curves, upper body fully exposed resting on white silk pillow, "
            "meeting the camera with an intensely direct inviting gaze — dark eyes full of open desire "
            "and invitation, lips slightly parted with a subtle knowing smile, natural black hair loose "
            "and tousled framing her face, strong muscular man's hand visible entering frame from right "
            "side resting possessively on the curve of her hip and waist, warm low side lighting from "
            "bedside lamp creating dramatic shadows and highlights that emphasize the curves of her body, "
            "photorealistic skin texture, luxury bedroom setting blurred in background, color graded "
            "warm amber tones, intimate seductive atmosphere"
        ),
    },
    {
        "filename": "scene-extrasuper.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4 lens, hyperrealistic 8k ultra-detailed, award-winning "
            "boudoir photography, Playboy editorial quality, beautiful nude real asian woman in her 20s "
            "lying fully face down on white satin sheets, slim perfectly toned body, bare back and "
            "buttocks and long legs fully exposed and visible, slowly turning head to look directly into "
            "camera over her shoulder with the most impossibly seductive expression — dark eyes "
            "heavy-lidded and half-closed, deeply inviting and knowing gaze that says everything without "
            "words, corner of lips curved in a lazy private smile, one arm bent with hand near her face, "
            "long natural black hair partially obscuring one side of her face in a disheveled tousled "
            "way, warm amber backlight raking across her bare back from behind creating dramatic "
            "highlights along spine and shoulder blades and emphasizing the curve of buttocks, deep warm "
            "shadows filling the other side, photorealistic skin texture with natural pores and warmth, "
            "white satin sheets with subtle wrinkles around her body, luxury bedroom blurred background, "
            "color graded warm amber and shadow tones"
        ),
    },
    {
        "filename": "scene-extrasuper-b.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 100mm f/2.8 macro lens, hyperrealistic 8k, fine art boudoir "
            "photography, artistic close-up shot of beautiful real asian woman's bare legs and lower "
            "body, slim toned legs with natural skin warmth, white silk satin sheets loosely draped in "
            "artistic folds across the upper thigh partially concealing and partially revealing, soft "
            "warm candlelight from multiple candles creating golden flickering illumination that catches "
            "the sheen of the silk and the luminosity of the skin, dramatic contrast between light and "
            "shadow emphasizing the sensual curves, shallow depth of field with beautifully blurred "
            "background, one candle with soft flame visible in background bokeh, photorealistic skin "
            "texture with natural smoothness, artistic and tasteful luxury boudoir composition, warm "
            "amber and cream color palette, fine art photography quality"
        ),
    },
    {
        "filename": "scene-ultimate.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 35mm f/2.0, hyperrealistic 8k ultra-detailed, award-winning "
            "intimate photography, cinematic wide shot, one extremely handsome muscular bare-chested "
            "asian man in his 30s with powerful physique lying in center of king-size bed, both arms "
            "around two beautiful nude real asian women in their 20s — the woman on his right side "
            "nuzzling her face into the curve of his neck with eyes closed in pure bliss, one arm "
            "draped across his chest, slim body pressed against his side; the woman on his left side "
            "resting her cheek on his chest looking up at him with adoring half-lidded eyes, slim "
            "fingers tracing along his collarbone; all three figures with skin glowing warmly under dim "
            "amber bedside lighting, white silk sheets tangled across lower bodies, luxury penthouse "
            "bedroom with large windows showing blurred city light bokeh behind them, photorealistic "
            "skin texture and natural warmth for all three subjects, deeply satisfied post-intimacy "
            "contentment on all faces, cinematic color graded warm tones"
        ),
    },
    {
        "filename": "scene-ultimate-b.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4 lens, hyperrealistic 8k, intimate portrait photography, "
            "two beautiful nude real asian women in their 20s lying close together on white silk sheets, "
            "both slim toned bodies with natural curves pressed together, the woman facing camera looking "
            "directly into the lens with heavy-lidded seductive eyes and a slow satisfied smile — her "
            "gaze direct and intimate as if sharing the memory of something deeply pleasurable; second "
            "woman behind her with eyes closed and a blissful smile, cheek resting on first woman's "
            "bare shoulder, one arm draped over her, natural black hair of both women tousled and "
            "disheveled, warm amber candlelight illuminating both figures from the side creating "
            "beautiful golden skin tones and soft shadows, photorealistic skin texture and natural "
            "warmth, intimate boudoir atmosphere, shallow depth of field, luxury bedroom"
        ),
    },
    {
        "filename": "mech-dual.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 100mm f/2.8 macro lens, hyperrealistic 8k, fine art beauty "
            "photography, intimate close-up artistic shot of beautiful real asian woman's bare collarbone "
            "and neck and shoulder area, flawless luminous skin with warm natural honey undertones, "
            "elegant bone structure with beautiful collarbone definition, one delicate hand resting "
            "softly against her own bare chest near the collarbone, head slightly tilted creating "
            "elegant neck line, chin and lower jaw visible at top of frame, long dark hair falling "
            "across one shoulder, soft directional warm light from one side creating gentle highlight "
            "and shadow that emphasizes the sculptural beauty of her skin and bone structure, "
            "photorealistic fine skin texture with natural pores, shallow depth of field with beautifully "
            "blurred neutral background, fine art beauty photography quality, warm cream and amber tones"
        ),
    },
    {
        "filename": "scene-ambient.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 35mm f/1.4 lens, hyperrealistic 8k, cinematic photography, "
            "beautiful real asian nude woman in her 20s standing alone at large floor-to-ceiling window "
            "of luxury high-rise penthouse, photographed from behind at medium distance, slim elegant "
            "body with natural feminine curves fully silhouetted against the blazing golden light of "
            "city skyline at dusk, her outline perfectly defined by the warm backlight — curve of bare "
            "shoulders, waist, hips, long legs, one hand raised touching the glass, head slightly bowed "
            "with hair falling forward creating a cascade of dark strands against the light, the city "
            "outside ablaze with thousands of amber and gold lights reflected in the glass, mysterious "
            "and deeply sensual atmosphere, cool blue room interior contrasting dramatically with warm "
            "golden exterior light, photorealistic quality, cinematic color grading with strong "
            "blue-gold contrast, mood of solitude and aftermath"
        ),
    },
]

# ── 主程式 ───────────────────────────────────────────────────
def main():
    client = genai.Client(api_key=API_KEY)
    total = len(SCENES)
    success = 0
    failed = []

    print(f"🌸 桃花島 Imagen 生圖開始（共 {total} 張）")
    print(f"📁 輸出目錄：{OUTPUT_DIR}\n")

    for i, scene in enumerate(SCENES, 1):
        filename = scene["filename"]
        output_path = OUTPUT_DIR / filename
        print(f"[{i}/{total}] 生成：{filename}")

        # 如果已存在就跳過
        if output_path.exists():
            print(f"  ⏭️  已存在，跳過")
            success += 1
            continue

        try:
            response = client.models.generate_images(
                model="imagen-4.0-generate-001",
                prompt=scene["prompt"],
                config=types.GenerateImagesConfig(
                    number_of_images=1,
                    aspect_ratio="16:9",      # 橫幅，適合 scene card
                    person_generation="allow_adult",
                ),
            )

            if response.generated_images:
                image_bytes = response.generated_images[0].image.image_bytes
                with open(output_path, "wb") as f:
                    f.write(image_bytes)
                print(f"  ✅ 已存：{output_path}")
                success += 1
            else:
                print(f"  ⚠️  無回傳圖片（可能被安全過濾器攔截）")
                failed.append(filename)

        except Exception as e:
            err = str(e)
            if "SAFETY" in err.upper() or "blocked" in err.lower():
                print(f"  🚫 被安全過濾器擋住：{filename}")
            else:
                print(f"  ❌ 錯誤：{err}")
            failed.append(filename)

        # 避免 API rate limit
        if i < total:
            time.sleep(3)

    # ── 結果摘要 ────────────────────────────────────────────
    print(f"\n{'='*50}")
    print(f"✅ 成功：{success}/{total} 張")
    if failed:
        print(f"⚠️  失敗或跳過（{len(failed)} 張）：")
        for f in failed:
            print(f"   - {f}")
        print("\n💡 失敗的圖請改用 Perchance Console 手動生成：")
        print("   scripts/perchance_console_v3.js")
    print(f"\n📁 圖片位置：{OUTPUT_DIR}")

if __name__ == "__main__":
    main()
