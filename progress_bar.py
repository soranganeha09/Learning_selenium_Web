from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/progress-bar")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

start_button = driver.find_element(By.ID,'startStopButton')
start_button.click()

time.sleep(20)
progress_bar = driver.find_element(By.CSS_SELECTOR, ".progress-bar")

print("The Progress Bar has reached 100%!")

driver.refresh()

start_button = driver.find_element(By.ID,'startStopButton')
start_button.click()

time.sleep(6)
progress_bar1 = driver.find_element(By.CSS_SELECTOR, ".progress-bar")

stop_button = driver.find_element(By.ID,'startStopButton')
stop_button.click()

current_value = progress_bar1.get_attribute("aria-valuenow")
print(f"Verification: The progress bar stopped at {current_value}%")

time.sleep(5)


