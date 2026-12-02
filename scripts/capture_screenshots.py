from pathlib import Path
from playwright.sync_api import sync_playwright

output = Path("docs/screenshots")
html_file = output / "salary-regression.html"
if not html_file.exists():
    raise SystemExit("Executed/exported notebook HTML was not found.")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page.goto(html_file.resolve().as_uri(), wait_until="load", timeout=120000)
    page.screenshot(path=str(output / "01-salary-regression-notebook.png"), full_page=True)
    browser.close()

print("Captured the saved Salary.ipynb notebook output in a browser.")
