from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

#Firstname
driver.find_element(By.ID,'firstName').send_keys("Demo")
time.sleep(2)

#Lastname
driver.find_element(By.ID,'lastName').send_keys("Test")
time.sleep(2)

#email
driver.find_element(By.ID,'userEmail').send_keys("demo@yopmail.com")
time.sleep(2)


#Gender
driver.find_element(By.XPATH,'//label[@class="custom-control-label"]')
time.sleep(2)


#Mobilenumber
driver.find_element(By.ID,'userNumber')
time.sleep(2)


#subjects
driver.find_element(By.XPATH,"//input[@id='subjectsInput']").send_keys("Good")
time.sleep(2)


#Hobbies
# Hobbies
driver.find_element(By.XPATH, "//label[text()='Sports']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//label[text()='Reading']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//label[text()='Music']").click()
time.sleep(1)




