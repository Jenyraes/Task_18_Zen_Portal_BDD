# Zen Portal BDD Automation

## Objective
Automate Zen Portal Login and Logout using Python Selenium, Behave BDD, POM, OOP and Allure.

## URL
https://www.zenclass.in/login

## Test Cases
- Successful Login
- Unsuccessful Login
- Username Input Validation
- Password Input Validation
- Login Button Validation
- Logout Validation

## Tools
- Python
- Selenium
- Behave
- Allure
- Page Object Model

## Run Tests

    behave

## Generate Allure Report

    behave -f allure_behave.formatter:AllureFormatter -o allure-results

    allure generate allure-results -o allure-report --clean

    allure open allure-report