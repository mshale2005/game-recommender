from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()
#options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)
username = input("Enter Backloggd username: ")
try:
    url = f"https://backloggd.com/u/{username}/"
    driver.get(url)

    wait = WebDriverWait(driver, 15)


    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    wait.until(
        EC.presence_of_element_located((By.ID, "profile-favorites"))
    )

    wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#profile-favorites img")
        )
    )

    imgs = driver.find_elements(By.CSS_SELECTOR, "#profile-favorites img")

    titles = []
    for img in imgs:
        alt = img.get_attribute("alt")
        if alt:
            titles.append(alt)

    # dedupe
    seen = set()
    final = []
    for t in titles:
        if t not in seen:
            seen.add(t)
            final.append(t)

    print("Favorite Games:")
    for t in final[:5]:
        print("-", t)

finally:
    driver.quit()