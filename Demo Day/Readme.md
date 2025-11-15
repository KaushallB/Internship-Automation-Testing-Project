# Selenium POM Test Automation

This repository contains test scripts written using Selenium and the Page Object Model (POM) for automating the testing of a stock market web application. The tests utilize Python, Selenium WebDriver, and the `selenium-page-factory` library for a structured and scalable approach to web automation.

## 📦 Prerequisites

Ensure you have Python installed. If not, download it from the official site:

👉 [Download Python](https://www.python.org/downloads/)

## 🔧 Setup & Installation

1. **Clone the repository**:
    ```bash
    git clone <your-repo-url>
    cd Important/POM
    ```

2. **Install dependencies**:
    ```bash
    pip install selenium pytest selenium-page-factory pytest-html pillow
    ```

    > Note: `pillow` is required for image comparison in visual regression tests (used via `from PIL import Image, ImageChops`).

## 🚀 Running the Tests

To run all tests inside the `tests/` directory (from inside the `Important/POM` folder):

```bash
pytest tests -s -v
