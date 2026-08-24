# Import Selenium classes
from selenium.webdriver.common.by import By

# Import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions
from selenium.webdriver.support import expected_conditions as EC


# Create LoginPage class
class LoginPage:

    # Email input field
    email = (
        By.XPATH,
        "//input[@placeholder='Enter your mail']"
    )

    # Password input field
    password = (
        By.XPATH,
        "//input[@placeholder='Enter your password ']"
    )

    # Sign In button
    login_button = (
        By.XPATH,
        "//button[normalize-space()='Sign in']"
    )

    # My Profile dropdown
    my_profile_dropdown = (
        By.CSS_SELECTOR,
        "p.avatar-profile-name"
    )

    # Refer a Friend popup close button
    refer_friend_close_button = (
        By.CSS_SELECTOR,
        "div.common-popup-close-icon-container"
    )

    # Popup close button
    popup_close_button = (
        By.CSS_SELECTOR,
        ".custom-close-button"
    )

    # Logout button
    logout_button = (
        By.XPATH,
        "//div[normalize-space()='Log out']"
    )

    # Invalid login error message
    error_message = (
        By.XPATH,
        "//p[normalize-space()='*Invalid email!']"
    )

    # Initialize driver
    def __init__(self, driver):
        self.driver = driver

    # Enter email
    def enter_email(self, email):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.email)
        ).send_keys(email)

    # Enter password
    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password)
        ).send_keys(password)

    # Click Sign In button
    def click_login_button(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    # Close Refer a Friend popup
    def close_refer_friend_popup(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.refer_friend_close_button
            )
        ).click()

    # Close popup after login
    def close_popup(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.popup_close_button
            )
        ).click()

    # Click My Profile dropdown
    def click_my_profile_dropdown(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.my_profile_dropdown
            )
        ).click()

    # Click Logout button
    def click_logout_button(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.logout_button
            )
        ).click()

    # Check email field is displayed
    def email_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.email)
        ).is_displayed()

    # Check email field is enabled
    def email_enabled(self):
        return self.driver.find_element(
            *self.email
        ).is_enabled()

    # Check password field is displayed
    def password_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password)
        ).is_displayed()

    # Check password field is enabled
    def password_enabled(self):
        return self.driver.find_element(
            *self.password
        ).is_enabled()

    # Check login button is displayed
    def login_button_displayed(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                self.login_button
            )
        ).is_displayed()

    # Check login button is enabled
    def login_button_enabled(self):
        return self.driver.find_element(
            *self.login_button
        ).is_enabled()