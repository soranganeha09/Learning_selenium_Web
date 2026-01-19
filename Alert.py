from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
driver.maximize_window()

alert1 = driver.find_element(By.ID,'alertButton')
alert1.click()
time.sleep(5)

alert = driver.switch_to.alert

# Get alert text
print("Alert says:", alert.text)

# Accept the alert (click OK)
alert.accept()

time.sleep(2)

#On button click, alert will appear after 5 seconds
driver.find_element(By.ID,"timerAlertButton").click()
time.sleep(5)
# Get alert text
print("Alert says:", alert.text)

# Accept the alert (click OK)
alert.accept()

time.sleep(2)


#On button click, confirm box will appear
driver.find_element(By.ID,'confirmButton')

#On button click, prompt box will appear
driver.find_element(By.ID,'promtButton')





driver.quit()