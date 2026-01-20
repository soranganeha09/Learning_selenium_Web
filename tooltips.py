import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.get("https://demoqa.com/tool-tips")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

#======for the hover action is used ==========#
actions = ActionChains(driver)

#======================Tool tips==========================#

# 1️wait it for button to be visible
hover_button = wait.until(
    EC.visibility_of_element_located((By.ID, "toolTipButton"))
)
actions.move_to_element(hover_button).perform()
time.sleep(5)