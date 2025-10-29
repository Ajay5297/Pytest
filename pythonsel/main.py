from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# ✅ Set Chrome options (optional)
options = Options()
options.add_argument("--start-maximized")     # start full screen
# options.add_argument("--headless")          # uncomment to run in headless mode

# ✅ Create WebDriver instance (no need for driver path!)
driver = webdriver.Chrome(options=options)

# ✅ Open a webpage
driver.get("https://www.facebook.com")

# ✅ Print title and URL
print("Page Title:", driver.title)
print("Current URL:", driver.current_url)

# ✅ Quit browser
driver.quit()
