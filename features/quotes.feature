Feature: Quotes Functionality

  Scenario: Quotes website open
    Given user is on quotes website
    Then quotes should be displayed

 Scenario: Successful login
    Given user is on quotes website
    When user click login link
    And user enter username
    And user enter password
    And user click login button
    Then user should be logged in successfully

  Scenario: Successful logout after login
    Given user is on quotes website
    When user click login link
    And user enter username
    And user enter password
    And user click login button
    And user click on logout button
    Then user should be logged out successfully

  Scenario: Filter quotes by tag name
    Given user is on quotes website
    When user clicks on tag "love"
    Then quotes related to "love" should be displayed  


 Scenario: View authors descrption
    Given user is on quotes website
    When user clicks on about link
    Then author details page should be displayed

  Scenario: Navigate to next page
    Given user is on quotes website
    When user clicks next button
    Then next page quotes should be displayed   


