from selenium import webdriver
from selenium.webdriver.common.by import By
import csv
import time

# OPEN CHROME
driver = webdriver.Chrome()

# MAXIMIZE WINDOW
driver.maximize_window()

# STEP 1 - OPEN LINKEDIN LOGIN
driver.get("https://www.linkedin.com/login")

print("Please login manually to LinkedIn...")

# WAIT FOR MANUAL LOGIN
time.sleep(40)

# STEP 2 - OPEN JOB SEARCH PAGE
driver.get("https://www.linkedin.com/jobs/search/?keywords=Java%20Developer%20Contract")

print("LinkedIn job search opened successfully!")

# WAIT FOR PAGE LOAD
time.sleep(10)

# STEP 3 - AUTOMATIC SCROLLING
for i in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    print(f"Scrolling... {i+1}")
    time.sleep(3)

# STEP 4 - EXTRACT JOB CARDS
jobs = driver.find_elements(By.CLASS_NAME, "job-card-container")

print("Total jobs found:", len(jobs))

# STEP 5 - SAVE TO CSV
with open("jobs.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # CSV HEADER
    writer.writerow(["Job Information"])

    # SAVE JOB DATA
    for job in jobs:
        text = job.text.strip()

        if text != "":
            print("Job Found:")
            print(text)
            print("-------------------")

            writer.writerow([text])

print("Job data saved successfully to jobs.csv")

# KEEP BROWSER OPEN
input("Press Enter to close browser...")

# CLOSE BROWSER
driver.quit()