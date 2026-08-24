# Zen Portal login and logout testing

Feature: Zen Portal Login

  # Check successful login
  Scenario: Successful Login
    Given I open the Zen Portal
    When I enter valid username
    And I enter valid password
    And I click the login button
    Then I should be successfully logged in

  # Check unsuccessful login
  Scenario: Unsuccessful Login
    Given I open the Zen Portal
    When I enter invalid username
    And I enter invalid password
    And I click the login button
    Then I should remain on the login page

  # Check username input box
  Scenario: Validate Username Input Box
    Given I open the Zen Portal
    Then username input box should be displayed
    And username input box should be enabled

  # Check password input box
  Scenario: Validate Password Input Box
    Given I open the Zen Portal
    Then password input box should be displayed
    And password input box should be enabled

  # Check login button
  Scenario: Validate Login Button
    Given I open the Zen Portal
    Then login button should be displayed
    And login button should be enabled

  # Check logout
  Scenario: Validate Logout Button
    Given I login with valid username and password
    When I click the logout button
    Then I should be redirected to the login page