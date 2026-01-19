from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/upload-download")
driver.maximize_window()
time.sleep(5)

#click on download
download = driver.find_element(By.XPATH,'//a[@id="downloadButton"]')
download.click()


file_path = "/home/aubergine/Downloads/sampleFile.jpeg"
upload_file = driver.find_element(By.ID,'uploadFile')
#upload_file.click()
upload_file.send_keys(file_path)
time.sleep(5)

# Verify uploaded file
uploaded_text = driver.find_element(By.ID, "uploadedFilePath").text
print("Uploaded:", uploaded_text)

assert "sampleFile.jpeg" in uploaded_text


driver.quit()



