import time
from selenium import webdriver
driver = webdriver.Chrome()
driver.maximize_window()

driver.get(r"http://216.48.184.249:5289/login")
time.sleep(2)

# Login
driver.find_element("css selector", "input[type='email']").send_keys("testing@aivoa.net")
# time.sleep(2)
driver.find_element("css selector", "input[type='password']").send_keys("password123")
# time.sleep(2)
driver.find_element("xpath", "//button[contains(text(),'Sign In to Workspace')]").click()
time.sleep(5)

# Step 4: Navigate to New Event page
driver.get(r"http://216.48.184.249:5289/quality/records/new?template_id=c5915aaf-6b3a-48b2-8b2a-190e8d1904c8")
time.sleep(5)

# Short Description
driver.find_element("id", "short_description_of_event").send_keys("When starting a deviation, focus on recording accurate facts—what happened, when it happened, and what was affected. Keep the information simple and factual.")
time.sleep(5)

# # Step 6: Select Preliminary Criticality
driver.find_element("id", "preliminary_criticality").click()
time.sleep(1)
driver.find_element("xpath", "//option[contains(text(),'Critical - Stop Operations')]").click()
time.sleep(1)

driver.find_element("xpath", "//select[@id='preliminary_criticality']").click()
time.sleep(2)
driver.find_element("xpath", "//option[text()='Critical - Stop Operations']").click()
time.sleep(2)

driver.find_element("xpath", "//select[@id='source_of_event']").click()
time.sleep(2)
driver.find_element("xpath", "//option[text()='Quality Control (Lab)']").click()
time.sleep(2)

driver.find_element("xpath", "//select[@id='department_owner']").click()
time.sleep(2)
driver.find_element("xpath", "//option[text()='Quality Control']").click()
time.sleep(2)

# # Step 10: Close browser
driver.close()
