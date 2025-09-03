"""
Account Controller for handling Yahoo account creation with Selenium
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import logging

class AccountController:
    def __init__(self, headless=False, delay=2):
        self.headless = headless
        self.delay = delay
        self.driver = None
        self.logger = logging.getLogger(__name__)
        
    def initialize_driver(self):
        """Initialize the Chrome WebDriver"""
        try:
            chrome_options = Options()
            if self.headless:
                chrome_options.add_argument("--headless")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            
            # You may need to specify the path to chromedriver if it's not in PATH
            # service = Service('/path/to/chromedriver')
            # self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            self.driver = webdriver.Chrome(options=chrome_options)
            self.driver.implicitly_wait(10)
            return True
        except Exception as e:
            self.logger.error(f"Failed to initialize WebDriver: {str(e)}")
            return False
    
    def create_account(self, first_name, last_name, email, password, phone):
        """Create a Yahoo account with the provided information"""
        if not self.driver:
            if not self.initialize_driver():
                return False, "Failed to initialize WebDriver"
        
        try:
            # Navigate to Yahoo registration page
            self.driver.get("https://login.yahoo.com/account/create")
            time.sleep(self.delay)
            
            # Fill in first name
            first_name_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.NAME, "firstName"))
            )
            first_name_field.send_keys(first_name)
            time.sleep(self.delay)
            
            # Fill in last name
            last_name_field = self.driver.find_element(By.NAME, "lastName")
            last_name_field.send_keys(last_name)
            time.sleep(self.delay)
            
            # Fill in email/username
            # Try multiple possible selectors for the email field
            email_selectors = [
                (By.NAME, "yid"),
                (By.ID, "usernamereg-yid"),
                (By.CSS_SELECTOR, "input[name='yid']"),
                (By.XPATH, "//input[@name='yid']")
            ]
            
            email_field = None
            for selector_type, selector_value in email_selectors:
                try:
                    email_field = self.driver.find_element(selector_type, selector_value)
                    break
                except:
                    continue
            
            if email_field is None:
                return False, "Could not find email/username field on the page"
            
            # Extract username from email (everything before @)
            username = email.split("@")[0]
            email_field.send_keys(username)
            time.sleep(self.delay)
            
            # Fill in password
            password_field = self.driver.find_element(By.NAME, "password")
            password_field.send_keys(password)
            time.sleep(self.delay)
            
            # Fill in phone number (if provided)
            if phone:
                try:
                    phone_field = self.driver.find_element(By.NAME, "phone")
                    phone_field.send_keys(phone)
                    time.sleep(self.delay)
                except:
                    # Phone field might not be present or required
                    pass
            
            # Submit the form
            submit_button = self.driver.find_element(By.ID, "reg-submit-button")
            submit_button.click()
            time.sleep(self.delay)
            
            # Check if account was created successfully
            # This is a simplified check - in reality, you'd need to handle verification
            if "challenge" in self.driver.current_url or "verify" in self.driver.current_url:
                return True, "Account created successfully! Please check your email/phone for verification."
            elif "success" in self.driver.current_url.lower():
                return True, "Account creation process completed successfully."
            else:
                # Check for error messages
                try:
                    error_element = self.driver.find_element(By.CLASS_NAME, "error-msg")
                    error_text = error_element.text
                    return False, f"Account creation failed: {error_text}"
                except:
                    return True, "Account creation process completed. Please check for verification if needed."
                
        except Exception as e:
            self.logger.error(f"Account creation failed: {str(e)}")
            return False, f"Account creation failed: {str(e)}"
        finally:
            # Don't quit the driver here if you want to keep the browser open
            # self.quit_driver()
            pass
    
    def quit_driver(self):
        """Quit the WebDriver"""
        if self.driver:
            self.driver.quit()
            self.driver = None