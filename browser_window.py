from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/browser-windows")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# Store the handle of the original tab
original_tab = driver.current_window_handle

New_Tab = driver.find_element(By.XPATH,"//button[@id='tabButton']")
New_Tab.click()
time.sleep(2)

# Get all open window handles
all_tabs = driver.window_handles

for tab in all_tabs:
    if tab != original_tab:
        driver.switch_to.window(tab)
        break

print("New tab title:", driver.title)

time.sleep(2)

# Switch back to the original tab
driver.switch_to.window(original_tab)
print("Back to original tab title:", driver.title)

time.sleep(2)

#New Windows

New_Window = driver.find_element(By.XPATH,'//button[@id="windowButton"]')
New_Window.click()
time.sleep(5)

# Get all open window handles
all_windows = driver.window_handles

# Switch to the new window (the one that is not the original tab)
for window in all_windows:
    if window != original_tab:  # skip original tab and previously opened tab
        driver.switch_to.window(window)
        break

print("New window title:", driver.title)

time.sleep(2)

# Switch back to the original tab
driver.switch_to.window(original_tab)
print("Back to original tab title:", driver.title)




#driver.quit()


