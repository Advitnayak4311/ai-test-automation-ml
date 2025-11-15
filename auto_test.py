from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# NEW Selenium 4.24+ syntax
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

print("🚀 Opening web app...")
driver.get("http://127.0.0.1:5000")

time.sleep(1)

print("👉 Clicking btn1...")
driver.find_element(By.ID, "btn1").click()

time.sleep(1)

print("👉 Clicking btn2...")
driver.find_element(By.ID, "btn2").click()

print("✅ Automated test completed successfully.")

driver.quit()
