import time
import pytest
from PIL import Image, ImageChops
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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
            <td><img src="Baseline/buy.png" width="400"></td>
            <td><img src="buypage.png" width="400"></td>
            <td><img src="diff_buy.png" width="400"></td>
        </tr>
    </table>
    </body>
    </html>
    """
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)


def test_buy_SS_comparison(setup):
    try:
        driver = setup
        driver.get("http://localhost:3000/login")

        # Login
        driver.find_element(By.NAME, "email").send_keys("Kaushalaaa@gmail.com")
        driver.find_element(By.NAME, "password").send_keys("Kaushal@123")
        driver.find_element(By.XPATH, "//button[text()='Login']").click()

        WebDriverWait(driver, 10).until(EC.url_contains("/dashboard"))

        # Navigate to /buy page
        driver.get("http://localhost:3000/buy")
        time.sleep(5)

        # Paths (inside Important/)
        baseline_ss_path = "Important/Regression_Screenshots/Baseline/buy.png"
        new_ss_path = "Important/Regression_Screenshots/buypage.png"
        diff_ss_path = "Important/Regression_Screenshots/diff_buy.png"
        report_path = "Important/Regression_Screenshots/visual_report.html"


        # Take new screenshot
        capture_screenshot(driver, new_ss_path)

        # Compare
        is_same = images_compare(baseline_ss_path, new_ss_path, diff_ss_path)

        # Generate report
        generate_html_report(
            baseline_img=baseline_ss_path,
            new_img=new_ss_path,
            diff_img=diff_ss_path,
            report_path=report_path,
            test_result=is_same
        )

        assert is_same, "Screenshots don't match! Check the difference!"

    except Exception as e:
        driver.save_screenshot("VisualRegressionError.png")
        print(f"Error is:{e}")
        raise
