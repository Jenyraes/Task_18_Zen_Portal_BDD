# Import Selenium
from selenium import webdriver


# Open browser before each scenario
def before_scenario(context, scenario):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()


# Close browser after each scenario
def after_scenario(context, scenario):
    context.driver.quit()