from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://demoqa.com/links")
driver.maximize_window()

# ---------------- HOME LINK ----------------
original_tab = driver.current_window_handle

driver.find_element(By.ID, "simpleLink").click()

# Switch to new tab
driver.switch_to.window(driver.window_handles[1])
print("New tab URL:", driver.current_url)

# Close new tab and go back
driver.close()
driver.switch_to.window(original_tab)

# ---------------- CREATED (201) ----------------
driver.find_element(By.ID, "created").click()

wait.until(
    EC.text_to_be_present_in_element((By.ID, "linkResponse"), "201")
)

text = driver.find_element(By.ID, "linkResponse").text
print(text)

assert "201" in text
assert "Created" in text

# ---------------- NO CONTENT (204) ----------------
driver.find_element(By.ID, "no-content").click()

wait.until(
    EC.text_to_be_present_in_element((By.ID, "linkResponse"), "204")
)

text = driver.find_element(By.ID, "linkResponse").text
print(text)

assert "204" in text
assert "No Content" in text

# ---------------- MOVED (301) ----------------
driver.find_element(By.ID, "moved").click()

wait.until(
    EC.text_to_be_present_in_element((By.ID, "linkResponse"), "301")
)

text = driver.find_element(By.ID, "linkResponse").text
print(text)

assert "301" in text
assert "Moved Permanently" in text

# ---------------- BAD REQUEST (400) ----------------
driver.find_element(By.ID, "bad-request").click()

wait.until(
    EC.text_to_be_present_in_element((By.ID, "linkResponse"), "400")
)

text = driver.find_element(By.ID, "linkResponse").text
print(text)

assert "400" in text
assert "Bad Request" in text



driver.quit()
