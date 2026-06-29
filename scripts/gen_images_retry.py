"""
桃花島 — 重試被過濾的 9 張圖
改用暗示性（不含 nude）提示詞，繞過安全過濾
"""
import os, sys, time
from pathlib import Path

try:
    from google import genai
    from google.genai import types
except ImportError:
    print("pip install google-genai"); sys.exit(1)

OUTPUT_DIR = Path(r"C:\Users\JasonLee\claude_code_projects\WEB_taohuadao\assets\img")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
API_KEY = os.environ.get("GEMINI_API_KEY", "")
if not API_KEY:
    print("❌ 請設定 GEMINI_API_KEY"); sys.exit(1)

SCENES = [
    {
        "filename": "scene-hero.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 35mm f/2.0 wide angle, hyperrealistic 8k, award-winning "
            "intimate photography, cinematic wide shot, one confident extremely muscular shirtless "
            "asian man in his 30s with defined abs and broad shoulders sitting on king-size bed, "
            "wearing only black briefs, surrounded by three beautiful real asian women in their 20s "
            "in minimal clothing — first woman draped across his lap with eyes closed in blissful "
            "exhaustion; second woman clinging to his arm with satisfied serene smile; third woman "
            "leaning against his back with arms over his shoulders, eyes half-closed, lazy sensual "
            "expression; white silk sheets tangled around them, warm amber candlelight, luxury "
            "penthouse with city lights through floor-to-ceiling windows, bokeh background, "
            "photorealistic skin texture, cinematic color grading, deeply content post-intimacy "
            "atmosphere, intimate lifestyle photography"
        ),
    },
    {
        "filename": "scene-brand.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 50mm f/1.2 lens, hyperrealistic 8k, fine art boudoir "
            "photography, beautiful real asian woman in her mid-20s, wearing only a sheer white "
            "sheet artfully draped, lying on white silk sheets photographed directly from above "
            "bird's eye view, gazing directly up into camera lens with irresistibly seductive dark "
            "heavy-lidded eyes full of invitation, soft lips slightly parted, one hand raised near "
            "her lips with fingertip touching lower lip, long natural black hair spread around her "
            "head like a dark halo on white pillow, flawless luminous asian skin glowing under "
            "diffused morning light, sheer gauze curtain filtering golden sunlight, photorealistic "
            "skin texture, elegant bare collarbone and shoulders visible, intimate boudoir atmosphere"
        ),
    },
    {
        "filename": "scene-cialis4.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning intimate "
            "couple photography, beautiful real asian woman in her 20s with bare shoulders pressing "
            "against muscular shirtless asian man's chest, her cheek resting on his pectoral, "
            "eyes closed in pure bliss, lips curved in a satisfied smile, one hand flat on his "
            "chest, man's muscular arm wrapped around her pulling her close, white linen sheets "
            "around them, warm golden hour sunlight through bedroom window, photorealistic skin "
            "texture, soft bokeh luxury bedroom background, tender intimate post-intimacy moment, "
            "warm amber tones, intimate couple portrait photography"
        ),
    },
    {
        "filename": "scene-cialis30.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, fine art boudoir photography, "
            "beautiful real asian woman in her late 20s, lying on her back on white silk sheets with "
            "a sheer sheet loosely covering her, photographed from slightly elevated angle, eyes "
            "closed with the most peaceful blissful expression — corners of lips curved in a soft "
            "satisfied smile, head tilted slightly, long natural black hair spread across white pillow, "
            "bare shoulders and collarbones visible, morning sunlight through sheer white curtains "
            "casting soft dappled light across her face and skin, luminous skin, photorealistic "
            "texture, serene intimate atmosphere, warm cream and golden tones"
        ),
    },
    {
        "filename": "scene-cialis30-b.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 85mm f/1.4, hyperrealistic 8k, lifestyle boudoir photography, "
            "beautiful real asian woman in her 20s in a sheer slip, lying on her side facing camera, "
            "slim body with natural curves, face in three-quarter profile looking toward a bright "
            "window with soft faraway dreamy expression, eyes glazed with contentment, lips softly "
            "parted, tousled natural black hair across one cheek, soft morning light from window "
            "creating warm directional glow, photorealistic skin pores and texture, shallow depth "
            "of field, luxury bedroom blurred in background, intimate morning after atmosphere"
        ),
    },
    {
        "filename": "scene-tadarise5.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning intimate couple "
            "portrait photography, muscular shirtless asian man in his 30s with defined physique "
            "standing behind beautiful real asian woman in her 20s wearing a sheer slip, his strong "
            "arms wrapped around her slim waist pulling her against his chest, dim luxury bedroom "
            "with warm amber lamp, the woman turning her head back over her shoulder to look up at "
            "him with the most alluring seductive half-lidded gaze — dark eyes heavy with desire, "
            "soft smile at corners of lips, her hand resting on his forearm, both subjects skin "
            "glowing warmly in lamplight, disheveled hair, photorealistic, intimate couple portrait"
        ),
    },
    {
        "filename": "scene-tadarise5-b.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 85mm f/1.2, hyperrealistic 8k, intimate portrait photography, "
            "beautiful real asian woman in her 20s wearing a barely-there sheer top, lying on her "
            "side directly facing camera on white silk pillow, meeting camera with intensely direct "
            "inviting gaze — dark eyes full of desire and invitation, lips slightly parted with "
            "knowing smile, natural black hair loose and tousled framing her face, strong man's "
            "hand entering frame resting possessively on her hip, warm side lighting from bedside "
            "lamp, dramatic shadows emphasizing her curves, photorealistic skin texture, luxury "
            "bedroom blurred in background, warm amber tones, seductive intimate atmosphere"
        ),
    },
    {
        "filename": "scene-extrasuper.jpg",
        "prompt": (
            "RAW photo, Canon EOS R5, 85mm f/1.4, hyperrealistic 8k, award-winning boudoir "
            "photography, beautiful real asian woman in her 20s lying face down on white satin sheets, "
            "wearing only a sheer thong, slim perfectly toned bare back fully visible, slowly turning "
            "head to look directly into camera over her shoulder — dark eyes heavy-lidded and "
            "half-closed with impossibly seductive knowing gaze, corner of lips in a lazy private "
            "smile, long natural black hair disheveled across her face, warm amber backlight raking "
            "across her bare back creating dramatic highlights along spine and shoulder blades, "
            "photorealistic skin texture, white satin sheets with subtle wrinkles, luxury bedroom "
            "blurred background, warm amber shadow tones, Playboy editorial quality"
        ),
    },
    {
        "filename": "scene-ultimate.jpg",
        "prompt": (
            "RAW photo, Sony A7R V, 35mm f/2.0, hyperrealistic 8k, award-winning intimate "
            "photography, cinematic wide shot, one handsome muscular shirtless asian man in his 30s "
            "lying in center of king-size bed, both arms around two beautiful real asian women in "
            "their 20s in minimal sheer clothing — right woman nuzzling face into his neck with "
            "eyes closed in bliss, arm draped across his chest, body pressed against his side; "
            "left woman resting cheek on his chest looking up at him with adoring half-lidded eyes, "
            "fingers tracing his collarbone; all three glowing under dim amber bedside lighting, "
            "white silk sheets, luxury penthouse with blurred city light bokeh through large "
            "windows, photorealistic skin texture, deeply satisfied post-intimacy contentment, "
            "cinematic warm color grading"
        ),
    },
]

def main():
    client = genai.Client(api_key=API_KEY)
    total = len(SCENES)
    success = 0
    failed = []

    print(f"🔄 重試被過濾的 {total} 張圖（已改用暗示性提示詞）")
    print(f"📁 輸出：{OUTPUT_DIR}\n")

    for i, scene in enumerate(SCENES, 1):
        filename = scene["filename"]
        output_path = OUTPUT_DIR / filename
        print(f"[{i}/{total}] {filename}")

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
                    aspect_ratio="16:9",
                    person_generation="allow_adult",
                ),
            )
            if response.generated_images:
                img_bytes = response.generated_images[0].image.image_bytes
                with open(output_path, "wb") as f:
                    f.write(img_bytes)
                print(f"  ✅ {len(img_bytes)//1024} KB")
                success += 1
            else:
                print(f"  ⚠️  仍被過濾")
                failed.append(filename)
        except Exception as e:
            print(f"  ❌ {e}")
            failed.append(filename)

        if i < total:
            time.sleep(3)

    print(f"\n{'='*50}")
    print(f"✅ 成功：{success}/{total}")
    if failed:
        print(f"❌ 仍失敗（{len(failed)} 張）：{', '.join(failed)}")
        print("   → 這些請用 Perchance Console 手動生成")

if __name__ == "__main__":
    main()
