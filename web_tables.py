from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/webtables")

wait = WebDriverWait(driver, 10)

#-------------------------------------------Add data -------------------------------------------------------#

Add = driver.find_element(By.ID,'addNewRecordButton')
Add.click()
time.sleep(5)

firstname = driver.find_element(By.ID,'firstName')
firstname.send_keys("John")

lastname = driver.find_element(By.ID,'lastName')
lastname.send_keys("Doe")

email = driver.find_element(By.ID,'userEmail')
email.send_keys("john@yopmail.com")


Age = driver.find_element(By.ID,'age')
Age.send_keys("26")

Salary = driver.find_element(By.ID,'salary')
Salary.send_keys("50000")

Department = driver.find_element(By.ID,'department')
Department.send_keys("QA")

Submit = driver.find_element(By.ID,'submit')
Submit.click()
time.sleep(5)
wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".rt-table"), "John"))

#-------------------------------------------Edit  data -------------------------------------------------------#


edit = wait.until(EC.presence_of_element_located((By.XPATH, "//svg[contains(@viewBox,'1024')]")))
edit.click()
Department = driver.find_element(By.ID,'department')
Department.send_keys("Software engineer - QA")

Submit = driver.find_element(By.ID,'submit')
Submit.click()

time.sleep(5)
wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".rt-table"), "Software engineer - QA"))

#-------------------------------------------Delete data -------------------------------------------------------#

Delete = driver.find_element(By.ID,'delete')
Delete.click()
