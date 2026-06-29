"""
重試 bg-g2, bg-g3 — 用更保守提示詞
"""
import os, sys, time
from pathlib import Path

try:
    from google import genai
    from google.genai import types
except ImportError:
    print("pip install google-genai"); sys.exit(1)

OUTPUT_DIR = Path(r"C:\Users\JasonLee\claude_code_projects\WEB_taohuadao\assets\img")
API_KEY = os.environ.get("GEMINI_API_KEY", "")
if not API_KEY:
    print("❌ 請設定 GEMINI_API_KEY"); sys.exit(1)

SCENES = [
    {
        "filename": "bg-g2.jpg",
        "prompt": (
            "RAW photo Sony A7R V 85mm f/1.2 hyperrealistic 8k lifestyle portrait, "
            "beautiful real asian woman in her mid-20s wearing a white silk camisole, "
            "lying on her side on white linen sheets, head resting on bent arm, "
            "soft natural black hair framing her face, "
            "looking at camera with calm soft half-lidded gaze, lips softly parted, "
            "bare shoulder and collarbone visible, soft diffused morning light, "
            "luxury bedroom blurred background, photorealistic skin, shallow depth of field"
        ),
    },
    {
        "filename": "bg-g3.jpg",
        "prompt": (
            "RAW photo Canon EOS R5 50mm f/1.8 hyperrealistic 8k portrait, "
            "beautiful real asian woman in her 20s in a black silk camisole, "
            "standing near large window at night, "
            "leaning shoulder against wall, looking toward camera with sidelong alluring glance, "
            "one hand resting at her collarbone, long dark hair over one shoulder, "
            "soft ambient city light creating gentle rim glow on hair and shoulders, "
            "photorealistic skin texture, cinematic warm tones, intimate portrait photography"
        ),
    },
]

def main():
    client = genai.Client(api_key=API_KEY)
    for i, scene in enumerate(SCENES, 1):
        filename = scene["filename"]
        output_path = OUTPUT_DIR / filename
        print(f"[{i}/{len(SCENES)}] {filename}")
        try:
            response = client.models.generate_images(
                model="imagen-4.0-generate-001",
                prompt=scene["prompt"],
                config=types.GenerateImagesConfig(
                    number_of_images=1,
                    aspect_ratio="9:16",
                    person_generation="allow_adult",
                ),
            )
            if response.generated_images:
                img_bytes = response.generated_images[0].image.image_bytes
                with open(output_path, "wb") as f:
                    f.write(img_bytes)
                print(f"  ✅ {len(img_bytes)//1024} KB")
            else:
                print(f"  ⚠️  仍被過濾")
        except Exception as e:
            print(f"  ❌ {e}")
        if i < len(SCENES):
            time.sleep(3)

if __name__ == "__main__":
    main()
