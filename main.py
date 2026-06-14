from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
# Import exceptions
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
import os
import time
from dotenv import load_dotenv

load_dotenv()

TINDOG_URL = os.environ["TINDOG_URL"]


# -----------------
def retry(func, retries=7, description=""):
    for i in range(retries):
        print(f"Attempt: {i + 1}, Description: {description}")
        try:
            return func()
        except ElementClickInterceptedException:
            if i == (retries - 1):
                raise

def login():
    login_button = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "button[class^='btn-tindog-login']")))
    login_button.click()

    facebark_login_button = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "button[class^='btn-facebark']")))
    facebark_login_button.click()

    base_window = driver.window_handles[0]
    fb_login_window = driver.window_handles[1]
    driver.switch_to.window(fb_login_window)
    print(driver.title)

    wait.until(ec.presence_of_element_located((By.TAG_NAME, "h1")))

    email_input = wait.until(ec.presence_of_element_located((By.ID, "email")))
    email_input.clear()
    email_input.send_keys(os.environ["ACCOUNT_EMAIL"])

    password_input = driver.find_element(By.ID, "pass")
    password_input.clear()
    password_input.send_keys(os.environ["ACCOUNT_PASSWORD"])

    submit_btn = driver.find_element(By.XPATH, "/html/body/div[2]/div/form/button")
    submit_btn.click()

    driver.switch_to.window(base_window)
    print(driver.title)


def allow_permissions():
    time.sleep(1)
    location_allow_button = wait.until(ec.element_to_be_clickable((By.XPATH, "/html/body/main/div/div/form/button")))
    location_allow_button.click()
    print("Access to location given")

    time.sleep(1)
    notification_allow_button = wait.until(ec.element_to_be_clickable((By.XPATH, "/html/body/main/div/div/form/button[1]")))
    notification_allow_button.click()
    print("Access to notifications given")

    time.sleep(1)
    cookies_allow_button = wait.until(ec.element_to_be_clickable((By.XPATH, "/html/body/main/div/div/form/button")))
    cookies_allow_button.click()
    print("Access to cookies given")


def press_like():
    like_button = wait.until(
        ec.presence_of_element_located(
            (By.XPATH, '//*[@id="like-button-container"]/form/button')
        )
    )

    driver.execute_script(
        "window.scrollTo({top: document.body.scrollHeight, behavior: 'instant'});"
    )

    wait.until(
        ec.element_to_be_clickable(
            (By.XPATH, '//*[@id="like-button-container"]/form/button')
        )
    )

    like_button.click()

    # time.sleep(1)
    # like_button = wait.until((ec.element_to_be_clickable((By.XPATH, '//*[@id="like-button-container"]/form/button'))))
    # like_button.click()
# -----------------

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get(TINDOG_URL)

wait = WebDriverWait(driver, 2)

# login with your facebook account
login()

# select the website permissions
allow_permissions()

# swiping right on the tindog page
wait.until(ec.presence_of_element_located((By.XPATH, "/html/body/main/div[2]")))
print("the Tindog page is loaded")

number_of_likes = 1
while number_of_likes <= 20:
    time.sleep(1)
    print(f"Like Count: {number_of_likes}")
    try:
        press_like()
        number_of_likes += 1
    except ElementClickInterceptedException:
        # Match popup is in the way — dismiss it and continue
        try:
            match_text = driver.find_element(By.TAG_NAME, value="h1").text
            match_description = driver.find_element(By.XPATH, value="/html/body/main/div[3]/p").text
            print(f"{match_text}!!! {match_description}")
            driver.find_element(By.CSS_SELECTOR, value='.match-popup a').click()
        except NoSuchElementException:
            time.sleep(2)
            retry(press_like, description="repressing the like button")
            number_of_likes += 1
    except NoSuchElementException:
        # Like button not loaded yet OR all dogs have been swiped — wait and retry
        time.sleep(2)
        retry(press_like, description="repressing the like button")
        number_of_likes += 1

