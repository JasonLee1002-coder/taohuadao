"""
桃花島 — 自動生圖腳本
使用 undetected-chromedriver 繞過 Cloudflare，在 Perchance 生成 6 張場景圖
"""
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, os, base64, requests, json

OUTPUT_DIR = r"C:\Users\JasonLee\claude_code_projects\WEB_taohuadao\assets\img"

SCENES = [
    {
        "filename": "scene-hero.jpg",
        "prompt": "masterpiece, best quality, photorealistic, cinematic lighting, muscular handsome asian man wearing black briefs standing confidently center, surrounded by 3 beautiful exhausted nude asian women lying on white silk sheets, disheveled hair, satisfied smiles, eyes half closed, soft warm bedroom lighting, luxury bedroom",
        "negative": "ugly, deformed, cartoon, anime, low quality, blurry"
    },
    {
        "filename": "scene-cialis4.jpg",
        "prompt": "masterpiece, best quality, photorealistic, beautiful nude asian woman hugging muscular man's bare chest, head resting on his shoulder, satisfied smile, eyes closed, messy white sheets, warm golden hour lighting, intimate atmosphere",
        "negative": "ugly, deformed, cartoon, anime, low quality"
    },
    {
        "filename": "scene-cialis30.jpg",
        "prompt": "masterpiece, best quality, photorealistic, beautiful nude asian woman lying on white silk sheets, eyes gently closed, satisfied blissful smile, disheveled hair spread on pillow, soft morning light, peaceful deeply content expression",
        "negative": "ugly, deformed, cartoon, anime, low quality"
    },
    {
        "filename": "scene-tadarise5.jpg",
        "prompt": "masterpiece, best quality, photorealistic, muscular man's strong arms wrapped around beautiful nude asian woman from behind, woman looking back over shoulder with seductive lazy gaze, alluring half-smile, soft bedroom lighting",
        "negative": "ugly, deformed, cartoon, anime, low quality"
    },
    {
        "filename": "scene-extrasuper.jpg",
        "prompt": "masterpiece, best quality, photorealistic, beautiful nude asian woman lying face down on white sheets, looking back at camera with dreamy seductive eyes, disheveled hair, lips slightly parted, soft warm light",
        "negative": "ugly, deformed, cartoon, anime, low quality"
    },
    {
        "filename": "scene-ultimate.jpg",
        "prompt": "masterpiece, best quality, photorealistic, cinematic, confident muscular asian man lying center, two beautiful nude asian women leaning against him on both sides, all satisfied relaxed expressions, luxury bedroom, dim warm lighting",
        "negative": "ugly, deformed, cartoon, anime, low quality"
    },
]

def save_image_from_src(img_src, filepath):
    """Download image from URL or base64 src"""
    if img_src.startswith("data:image"):
        # base64
        header, data = img_src.split(",", 1)
        img_bytes = base64.b64decode(data)
        with open(filepath, "wb") as f:
            f.write(img_bytes)
    else:
        # URL
        r = requests.get(img_src, timeout=30)
        with open(filepath, "wb") as f:
            f.write(r.content)
    print(f"  ✅ 已存：{filepath}")

def main():
    print("🚀 啟動 undetected Chrome...")
    options = uc.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    # Don't use headless - Cloudflare detects it
    driver = uc.Chrome(options=options, version_main=149)
    wait = WebDriverWait(driver, 60)

    print("🌐 開啟 Perchance NSFW 生圖器...")
    driver.get("https://perchance.org/ai-nsfw-image-generator")

    print("⏳ 等待 Cloudflare 驗證（如有需要請手動點擊）...")
    # Wait for page to fully load past Cloudflare
    time.sleep(8)

    # Check if still on Cloudflare page
    for _ in range(10):
        if "perchance.org" in driver.current_url and "Content Warning" not in driver.title and "請稍候" not in driver.title:
            break
        print("  等待通過 Cloudflare...")
        time.sleep(3)

    # Handle content warning if present
    try:
        change_pref = driver.find_element(By.XPATH, "//*[contains(text(), 'change preferences')]")
        change_pref.click()
        time.sleep(2)
        # Set to Warn (most permissive available)
        select = driver.find_element(By.TAG_NAME, "select")
        for option in select.find_elements(By.TAG_NAME, "option"):
            if "Warn" in option.text or "warn" in option.text:
                option.click()
                break
        save_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Save')]")
        save_btn.click()
        time.sleep(3)
    except:
        pass

    print("✅ 頁面載入完成，切換到生圖 iframe...")

    # Wait for iframe
    time.sleep(5)

    # Switch to iframe
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    print(f"  找到 {len(iframes)} 個 iframe")

    generator_frame = None
    for iframe in iframes:
        src = iframe.get_attribute("src") or ""
        if "perchance" in src or src == "":
            generator_frame = iframe
            break

    if generator_frame:
        driver.switch_to.frame(generator_frame)
        print("  已切換到 iframe")

    time.sleep(3)

    for i, scene in enumerate(SCENES):
        print(f"\n🎨 生成第 {i+1}/6 張：{scene['filename']}")

        try:
            # Find prompt textarea
            prompt_el = None
            for selector in ["textarea", "input[type='text']", "[placeholder]", "#prompt", ".prompt"]:
                try:
                    els = driver.find_elements(By.CSS_SELECTOR, selector)
                    if els:
                        prompt_el = els[0]
                        break
                except:
                    pass

            if not prompt_el:
                print("  ⚠️ 找不到 prompt 輸入框，嘗試用 JS...")
                inputs = driver.execute_script("return Array.from(document.querySelectorAll('textarea, input[type=text]'))")
                if inputs:
                    prompt_el = inputs[0]

            if prompt_el:
                prompt_el.clear()
                prompt_el.send_keys(scene["prompt"])
                print(f"  ✅ Prompt 已輸入")

            # Find and fill negative prompt
            try:
                neg_els = driver.find_elements(By.CSS_SELECTOR, "textarea:nth-of-type(2), #negativePrompt, .negative-prompt")
                if neg_els:
                    neg_els[0].clear()
                    neg_els[0].send_keys(scene["negative"])
            except:
                pass

            # Click generate button
            generate_btn = None
            for selector in ["button[onclick*='generate']", ".generate-btn", "#generateBtn", "button"]:
                try:
                    btns = driver.find_elements(By.CSS_SELECTOR, selector)
                    for btn in btns:
                        if any(word in btn.text.lower() for word in ["generate", "生成", "create", "make"]):
                            generate_btn = btn
                            break
                    if generate_btn:
                        break
                except:
                    pass

            if generate_btn:
                generate_btn.click()
                print("  ⏳ 等待生圖（最多 60 秒）...")
            else:
                print("  ⚠️ 找不到生成按鈕，截圖後繼續...")

            # Wait for image
            img_found = False
            for _ in range(20):
                time.sleep(3)
                try:
                    imgs = driver.find_elements(By.CSS_SELECTOR, "img[src*='data:image'], img.generated, #outputImage, .output-image img")
                    for img in imgs:
                        src = img.get_attribute("src")
                        if src and len(src) > 100:
                            filepath = os.path.join(OUTPUT_DIR, scene["filename"])
                            save_image_from_src(src, filepath)
                            img_found = True
                            break
                    if img_found:
                        break
                except Exception as e:
                    pass

            if not img_found:
                # Take screenshot as fallback
                screenshot_path = os.path.join(OUTPUT_DIR, scene["filename"].replace(".jpg", "_screenshot.png"))
                driver.save_screenshot(screenshot_path)
                print(f"  ⚠️ 未找到圖片，截圖存至：{screenshot_path}")

        except Exception as e:
            print(f"  ❌ 錯誤：{e}")

        time.sleep(5)

    print("\n✅ 全部完成！")
    input("按 Enter 關閉瀏覽器...")
    driver.quit()

if __name__ == "__main__":
    main()
