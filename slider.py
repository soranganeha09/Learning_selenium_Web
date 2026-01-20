from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/slider")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
actions = ActionChains(driver)

slider = wait.until(
    EC.presence_of_element_located((By.XPATH, "//input[@type='range']"))
)
actions.click_and_hold(slider).move_by_offset(90,0).release().perform()
print("moving right ")
time.sleep(5)

actions.click_and_hold(slider).move_by_offset(-30,0).release().perform()
print("moving left ")
time.sleep(5)

result = driver.find_element(By.ID, "sliderValue").get_attribute("value")
print(f"The slider is now at: {result}")
time.sleep(5)

time.sleep(2)
driver.quit()

#.get_attribute("value") for inputs, sliders, and textboxes.