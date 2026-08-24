# Import Behave
from behave import given, when, then

# Import Allure
import allure

# Import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions
from selenium.webdriver.support import expected_conditions as EC

# Import LoginPage
from pages.login_page import LoginPage


# Zen Portal URL
URL = "https://www.zenclass.in/login"

# Valid login details
VALID_EMAIL = "raesjeny@gmail.com"
VALID_PASSWORD = "Life@123"

# Invalid login details
INVALID_EMAIL = "xyz@gmail.com"
INVALID_PASSWORD = "abc"


# Open Zen Portal
@given("I open the Zen Portal")
def open_zen_portal(context):

    # Open Zen Portal
    context.driver.get(URL)

    # Create LoginPage object
    context.login = LoginPage(context.driver)


# Enter valid username
@when("I enter valid username")
def enter_valid_username(context):

    # Enter valid email
    context.login.enter_email(VALID_EMAIL)


# Enter valid password
@when("I enter valid password")
def enter_valid_password(context):

    # Enter valid password
    context.login.enter_password(VALID_PASSWORD)


# Enter invalid username
@when("I enter invalid username")
def enter_invalid_username(context):

    # Enter invalid email
    context.login.enter_email(INVALID_EMAIL)


# Enter invalid password
@when("I enter invalid password")
def enter_invalid_password(context):

    # Enter invalid password
    context.login.enter_password(INVALID_PASSWORD)


# Click login button
@when("I click the login button")
def click_login_button(context):

    # Click Sign In button
    context.login.click_login_button()


# Verify successful login
@then("I should be successfully logged in")
def verify_successful_login(context):

    # Wait for My Profile after successful login
    profile = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(
            context.login.my_profile_dropdown
        )
    )

    # Close popup after login
    try:
        context.login.close_popup()
    except Exception:
        pass

    # Verify My Profile is displayed
    assert profile.is_displayed()

    # Attach screenshot to Allure
    allure.attach(
        context.driver.get_screenshot_as_png(),
        name="Successful Login",
        attachment_type=allure.attachment_type.PNG
    )


# Verify unsuccessful login
@then("I should remain on the login page")
def verify_unsuccessful_login(context):

    # Wait for invalid login error message
    error = WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(
            context.login.error_message
        )
    )

    # Verify error message
    assert error.is_displayed()

    # Attach screenshot to Allure
    allure.attach(
        context.driver.get_screenshot_as_png(),
        name="Unsuccessful Login",
        attachment_type=allure.attachment_type.PNG
    )


# Verify username input box is displayed
@then("username input box should be displayed")
def verify_username_displayed(context):

    # Verify email field
    assert context.login.email_displayed()


# Verify username input box is enabled
@then("username input box should be enabled")
def verify_username_enabled(context):

    # Verify email field is enabled
    assert context.login.email_enabled()


# Verify password input box is displayed
@then("password input box should be displayed")
def verify_password_displayed(context):

    # Verify password field
    assert context.login.password_displayed()


# Verify password input box is enabled
@then("password input box should be enabled")
def verify_password_enabled(context):

    # Verify password field is enabled
    assert context.login.password_enabled()


# Verify login button is displayed
@then("login button should be displayed")
def verify_login_button_displayed(context):

    # Verify login button
    assert context.login.login_button_displayed()


# Verify login button is enabled
@then("login button should be enabled")
def verify_login_button_enabled(context):

    # Verify login button is enabled
    assert context.login.login_button_enabled()


# Login with valid details
@given("I login with valid username and password")
def login_with_valid_details(context):

    # Open Zen Portal
    context.driver.get(URL)

    # Create LoginPage object
    context.login = LoginPage(context.driver)

    # Enter valid email
    context.login.enter_email(VALID_EMAIL)

    # Enter valid password
    context.login.enter_password(VALID_PASSWORD)

    # Click login button
    context.login.click_login_button()

    # Wait for My Profile
    WebDriverWait(context.driver, 10).until(
        EC.visibility_of_element_located(
            context.login.my_profile_dropdown
        )
    )


# Click logout button
@when("I click the logout button")
def click_logout_button(context):

    # Close Refer a Friend popup if it appears
    try:
        context.login.close_refer_friend_popup()
    except Exception:
        pass

    # Close another popup if it appears
    try:
        context.login.close_popup()
    except Exception:
        pass

    # Click My Profile
    context.login.click_my_profile_dropdown()

    # Click Logout
    context.login.click_logout_button()


# Verify logout
@then("I should be redirected to the login page")
def verify_logout(context):

    # Wait until login page is displayed
    WebDriverWait(context.driver, 10).until(
        EC.url_contains("/login")
    )

    # Verify login page URL
    assert "/login" in context.driver.current_url

    # Attach screenshot to Allure
    allure.attach(
        context.driver.get_screenshot_as_png(),
        name="Logout",
        attachment_type=allure.attachment_type.PNG
    )