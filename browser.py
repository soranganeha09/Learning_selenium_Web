from selenium import webdriver
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.remote.webelement import WebElement

# Launch Chrome browser
driver = webdriver.Chrome()

driver.maximize_window()

# Open a website
driver.get("https://www.toolsqa.com/")

# Maximize browser window
driver.maximize_window()

# Print page title
print("Page Title:", driver.title)

# Wait for 5 seconds
time.sleep(5)

#driver.refresh()

#driver.find_element(By.XPATH,'//a[@class="btn btn-primary-shadow btn-block"]').click()
#time.sleep(5)

#driver.back()
#time.sleep(5)

#driver.forward()

driver.execute_script("window.scrollBy(0, 1600);")

element = driver.find_element(By.XPATH,'//input[@id="subscriber-email"]')
element.send_keys("neha@yopmail.com")
element.clear()
element.send_keys("neha@yopmail.com")


driver.find_element(By.XPATH,'//button[@class="subscribe__email--submit"]').click()
time.sleep(5)




# Close the browser
driver.quit()
