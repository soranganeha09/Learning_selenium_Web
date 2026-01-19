from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/checkbox")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# 1 Click visible checkbox (span)
checkbox_span = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//span[@class='rct-checkbox']")
    )
)
checkbox_span.click()
time.sleep(2)

# 2️ Locate the REAL checkbox input.
checkbox_input = driver.find_element(
    By.XPATH, "//span[@class='rct-checkbox']/preceding-sibling::input"
)

# 3️Verify selection
if checkbox_input.is_selected():
    print("Checkbox is SELECTED")
else:
    print("Checkbox is NOT selected")

if checkbox_span.is_displayed():
    print("Checkbox is DISPLAYED")
else:
    print("Checkbox is NOT displayed")

if checkbox_span.is_enabled():
    print("Checkbox is enabled")
else:
    print("Checkbox is NOT enabled")

# 4️Expand all
expand_all_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//*[local-name()='svg' and contains(@class,'rct-icon-expand-all')]")
    )
)
expand_all_btn.click()

collapse_all_btn = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, "//*[local-name()='svg' and contains(@class,'rct-icon-collapse-all')]")
    )
)

collapse_all_btn.click()
print("Clicked on collapse (-) button")

time.sleep(3)
driver.quit()
