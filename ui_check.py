from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_portal_login():
    print("[FRONTEND TEST] Launching automated browser test...")
    
    
    driver = webdriver.Chrome()
    
    try:
        url = "https://www.saucedemo.com/"
        driver.get(url)
        driver.maximize_window()
        print(f"Navigated to: {url}")
        
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        print("Credentials entered into login form.")
        
        driver.find_element(By.ID, "login-button").click()
        time.sleep(2) # Brief pause to observe the page load
        
        current_url = driver.current_url
        if "inventory.html" in current_url:
            print("-----------------------------------------")
            print("SUCCESS: Automated login verified!")
            print(f"Redirected to Dashboard: {current_url}")
            print("-----------------------------------------")
        else:
            print("FAIL: Login failed or redirected to wrong URL.")

    except Exception as e:
        print(f"ERROR during automation run: {e}")
        
    finally:
        driver.quit()
        print("Browser session closed safely.")

if __name__ == "__main__":
    test_portal_login()