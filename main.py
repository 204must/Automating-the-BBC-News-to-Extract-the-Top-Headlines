from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.bbc.com/news")
time.sleep(3)
headlines = driver.find_elements(By.CSS_SELECTOR, "h2[data-testid='card-headline']")[:5]
for i, headline in enumerate(headlines, 1):
    print(f"Headline {i}: {headline.text}")
driver.quit()
