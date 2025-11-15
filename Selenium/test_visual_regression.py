import time
import pytest
from PIL import Image, ImageChops
from selenium import webdriver


@pytest.fixture(scope="function")
def setup():
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()


def capture_screenshot(driver, file_path):
    driver.save_screenshot(file_path)


def images_compare(baseline_img, new_img, diff_img):
    try:
        img1 = Image.open(baseline_img).convert("RGB")
        img2 = Image.open(new_img).convert("RGB")

        if img1.size != img2.size:
            img2 = img2.resize(img1.size)

        diff = ImageChops.difference(img1, img2)

        if diff.getbbox():
            diff.save(diff_img)
            return False
        return True

    except Exception as e:
        print(f"Error comparing images: {e}")
        return False


def generate_html_report(baseline_img, new_img, diff_img, report_path, test_result):
    html_content = f"""
    <html>
    <head><title>Visual Regression Report</title></head>
    <body style="font-family:Arial;margin:40px;">
    <h1>Visual Regression Report</h1>
    <h2>Status: {"✅ Pass" if test_result else "❌ Fail"}</h2>
    <table border="1" style="border-collapse:collapse;text-align:center;">
        <tr>
            <th>Baseline Image</th>
            <th>New Screenshot</th>
            <th>Difference</th>
        </tr>
        <tr>
            <td><img src="{baseline_img}" width="400"></td>
            <td><img src="{new_img}" width="400"></td>
            <td><img src="{diff_img}" width="400"></td>
        </tr>
    </table>
    </body>
    </html>
    """
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)


def test_home_SS_comparison(setup):
    driver = setup
    driver.get("http://localhost:3000")
    time.sleep(3)

    # Paths (your directories must already exist)
    new_ss_path = "Regression_Screenshots/home.png"
    baseline_ss_path = "Regression_Screenshots/Baseline/home.png"
    diff_ss_path = "Regression_Screenshots/diff_home.png"
    report_path = "Regression_Screenshots/visual_report.html"

    capture_screenshot(driver, new_ss_path)

    is_same = images_compare(baseline_ss_path, new_ss_path, diff_ss_path)

    generate_html_report(
        baseline_img="../Regression_Screenshots/Baseline/home.png",
        new_img="../Regression_Screenshots/home.png",
        diff_img="../Regression_Screenshots/diff_home.png",
        report_path=report_path,
        test_result=is_same
    )

    assert is_same, "Screenshots don't match! Check the difference!"


