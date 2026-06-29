"""
桃花島 — 生成 bg-g1~6 擬真人像（商品區背景馬賽克）
替換動漫風格為擬真成人攝影風格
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
        "filename": "bg-g1.jpg",
        "prompt": (
            "RAW photo Canon EOS R5 85mm f/1.4 hyperrealistic 8k fine art portrait, "
            "beautiful real asian woman in her 20s wearing a deep red silk slip dress with thin straps, "
            "sitting on edge of king-size bed with white satin sheets, one knee drawn up, "
            "looking directly into camera with heavy-lidded seductive dark eyes and a knowing half-smile, "
            "long natural black hair loose over one shoulder, warm amber bedside lamp creating golden "
            "sidelight across her bare collarbone and arms, luxury bedroom blurred background, "
            "photorealistic skin texture, soft bokeh, intimate boudoir portrait photography"
        ),
    },
    {
        "filename": "bg-g2.jpg",
        "prompt": (
            "RAW photo Sony A7R V 85mm f/1.2 hyperrealistic 8k lifestyle portrait, "
            "beautiful real asian woman in her mid-20s in a white sheer silk slip, "
            "lying on her side on white silk sheets facing camera, head resting on bent arm, "
            "soft natural black hair framing her face, looking at camera with calm seductive half-lidded gaze, "
            "lips softly parted, bare shoulder and collarbone glowing under soft diffused morning light, "
            "sheer curtain filtering warm sunlight, luxury bedroom atmosphere, "
            "photorealistic skin pores and warmth, shallow depth of field, elegant intimate portrait"
        ),
    },
    {
        "filename": "bg-g3.jpg",
        "prompt": (
            "RAW photo Canon EOS R5 50mm f/1.8 hyperrealistic 8k boudoir portrait, "
            "beautiful real asian woman in her 20s in black silk lingerie with lace trim, "
            "standing near large window with city night lights bokeh behind her, "
            "leaning shoulder against window frame, face in soft three-quarter profile, "
            "looking toward camera with alluring sidelong glance and subtle smile, "
            "one hand resting lightly at her collarbone, long dark hair over one shoulder, "
            "city light creating a rim of soft blue and gold glow on her hair and shoulders, "
            "photorealistic skin texture, cinematic color grading, intimate night portrait"
        ),
    },
    {
        "filename": "bg-g4.jpg",
        "prompt": (
            "RAW photo Sony A7R V 85mm f/1.4 hyperrealistic 8k editorial portrait, "
            "beautiful real asian woman in her late 20s wearing a sheer ivory blouse slipping off one shoulder, "
            "seated on plush velvet chair, legs crossed elegantly, "
            "chin tilted up slightly, meeting camera with an intense confident seductive gaze, "
            "full lips with subtle smile, natural wavy black hair, "
            "warm amber and rose studio lighting creating soft dramatic shadows, "
            "photorealistic skin texture luminous under light, luxury interior blurred background, "
            "high fashion boudoir editorial photography"
        ),
    },
    {
        "filename": "bg-g5.jpg",
        "prompt": (
            "RAW photo Canon EOS R5 85mm f/1.4 hyperrealistic 8k intimate portrait, "
            "beautiful real asian woman in her 20s in a blush pink silk chemise, "
            "lying face up on white linen pillows, head turned slightly toward camera, "
            "dark half-lidded eyes with heavy lashes looking directly into lens with dreamy expression, "
            "lips parted with the faintest satisfied smile, tousled natural black hair spread on pillow, "
            "bare shoulder and collarbone glowing, soft dappled morning light through white curtains, "
            "warm cream tones, photorealistic skin with natural texture, intimate morning boudoir atmosphere"
        ),
    },
    {
        "filename": "bg-g6.jpg",
        "prompt": (
            "RAW photo Sony A7R V 85mm f/1.2 hyperrealistic 8k fine art portrait, "
            "beautiful real asian woman in her 20s in a dark navy blue silk slip, "
            "standing in doorway of luxury bathroom, one hand on doorframe, "
            "body turned three-quarters toward camera, looking back over shoulder with irresistibly "
            "seductive heavy-lidded gaze and a mysterious private smile, "
            "long natural black hair falling in loose waves down her bare back, "
            "warm amber backlight from bathroom creating rim lighting along her shoulders and silhouette, "
            "photorealistic skin texture, cinematic warm amber tones, intimate lifestyle portrait"
        ),
    },
]

def main():
    client = genai.Client(api_key=API_KEY)
    total = len(SCENES)
    success = 0
    failed = []

    print(f"🔄 生成 {total} 張擬真背景馬賽克圖")
    print(f"📁 輸出：{OUTPUT_DIR}\n")

    for i, scene in enumerate(SCENES, 1):
        filename = scene["filename"]
        output_path = OUTPUT_DIR / filename
        print(f"[{i}/{total}] {filename}")

        try:
            response = client.models.generate_images(
                model="imagen-4.0-generate-001",
                prompt=scene["prompt"],
                config=types.GenerateImagesConfig(
                    number_of_images=1,
                    aspect_ratio="9:16",   # 直式，適合背景馬賽克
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
                print(f"  ⚠️  被過濾")
                failed.append(filename)
        except Exception as e:
            print(f"  ❌ {e}")
            failed.append(filename)

        if i < total:
            time.sleep(3)

    print(f"\n{'='*50}")
    print(f"✅ 成功：{success}/{total}")
    if failed:
        print(f"❌ 失敗：{', '.join(failed)}")

if __name__ == "__main__":
    main()
