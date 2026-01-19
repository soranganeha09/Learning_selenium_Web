from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/radio-button")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

yes = driver.find_element(By.XPATH,"//label[text()='Yes']")
yes.click()
time.sleep(5)

yes_radio = driver.find_element(By.XPATH,'//input[@id="yesRadio"]')
if yes_radio.is_selected():
    print("Radio button is SELECTED")
else:
    print("Radio button is NOT selected")

result_text = wait.until(
    EC.visibility_of_element_located(
        (By.XPATH, "//p[@class='mt-3']")
    )
)

# Verify text
expected_text = "You have selected Yes"
actual_text = result_text.text

if expected_text in actual_text:
    print("Text verified successfully:", actual_text)
else:
    print("Text verification FAILED:", actual_text)

impressive_label = driver.find_element(By.XPATH, "//label[contains(text(),'Impressive')]")
impressive_label.click()
time.sleep(2)

# Locate actual RADIO INPUT for Impressive
impressive_radio = driver.find_element(
    By.XPATH, "//input[@id='impressiveRadio']"
)

# Verify selection
if impressive_radio.is_selected():
    print("Radio button is SELECTED")
else:
    print("Radio button is NOT selected")



No = driver.find_element(By.XPATH,"//label[text()='No']")
No.click()

no_radio_input = driver.find_element(By.XPATH, "//input[@id='noRadio']")

if no_radio_input.is_enabled():
    print("No radio button is ENABLED")
else:
    print("No radio button is DISABLED")





driver.quit()



