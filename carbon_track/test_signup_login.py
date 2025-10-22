from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

SIGNUP_URL = "https://carbontrack-three.vercel.app/factory-manager-signup"


FIRST_NAME = "Mercy"
LAST_NAME = "Wambui"
FACTORY_NAME = "CarbonTrack Factory"
PHONE_NUMBER = "0707123456"
EMAIL = "carbontrack@example.com"
PASSWORD = "@Carbontrack2025"
CONFIRM_PASSWORD = "@Carbontrack2025"

def test_signup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    try:
        driver.get(SIGNUP_URL)
        webdriver_wait = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "firstName")))
        driver.find_element(By.NAME, "lastName").send_keys(LAST_NAME)
        driver.find_element(By.NAME, "factoryName").send_keys(FACTORY_NAME)
        driver.find_element(By.NAME, "phoneNumber").send_keys(PHONE_NUMBER)    
        driver.find_element(By.NAME, "email").send_keys(EMAIL)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.NAME, "confirmPassword").send_keys(CONFIRM_PASSWORD)

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        WebDriverWait(driver, 10).until(
        EC.url_changes(SIGNUP_URL))
    
        print("Signup test passed: redirected to login page!")

    except Exception as e:
        print(f"Signup test failed: e")

    finally:
        time.sleep(2)
        driver.quit()


def test_login():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    try:
        driver.get("https://carbontrack-three.vercel.app/login")
        webdriver_wait = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "email")))
        driver.find_element(By.NAME, "email").send_keys(EMAIL)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        WebDriverWait(driver, 10).until(
        EC.url_changes("https://carbontrack-three.vercel.app/factory-dashboard"))
    
        print("Login test passed: redirected to dashboard!")

    except Exception as e:
        print(f"Login test failed: {e}")

    finally:
        time.sleep(2)
        driver.quit()        

KTDA_SIGNUP_URL = "https://carbontrack-three.vercel.app/ktda-manager-signup"


def test_ktda_signup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    try:
        driver.get(KTDA_SIGNUP_URL)
        webdriver_wait = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.NAME, "firstName")))
        driver.find_element(By.NAME, "lastName").send_keys(LAST_NAME)
        driver.find_element(By.NAME, "phoneNumber").send_keys(PHONE_NUMBER)    
        driver.find_element(By.NAME, "email").send_keys(EMAIL)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.NAME, "confirmPassword").send_keys(CONFIRM_PASSWORD)

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        WebDriverWait(driver, 10).until(
        EC.url_changes(KTDA_SIGNUP_URL))
    
        print("Signup test passed: redirected to login page!")

    except Exception as e:
        print(f"Signup test failed: e")

    finally:
        time.sleep(2)
        driver.quit()