from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv
fields = ['game1', 'game2', 'game3', 'game4', 'game5']
data = []
with open("usernames.csv", "r", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        data.append(row[0])


def scrape_top_games(list_of_usernames): 
    options = Options()
#options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    try:
        for i in range(len(list_of_usernames)):
            url = f"https://backloggd.com/u/{list_of_usernames[i]}/"
            print(f"Scraping {list_of_usernames[i]}'s profile...")
            driver.get(url)

            wait = WebDriverWait(driver, 15)


            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            try:
                wait.until(
                    EC.presence_of_element_located((By.ID, "profile-favorites"))
                )
            except: continue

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
            with open("data.csv", "a", newline="", encoding="utf-8", errors="replace") as file:
                writer = csv.writer(file)
                #writer.writerow(fields)
                writer.writerow(titles)

            print(titles)
            print(fields)
            seen = set()
            final = []
            for t in titles:
                if t not in seen:
                    seen.add(t)
                    final.append(t)

            print("Favorite Games:")
            for t in final[:5]:
                print("-", t)
                print(final)




    finally:
        driver.quit()



print("Scraping top games from Backloggd profiles...")    
scrape_top_games(data)
filename = "data.csv"
