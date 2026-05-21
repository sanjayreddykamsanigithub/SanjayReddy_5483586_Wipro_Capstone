Feature: BigBasket Negative Test Cases

  Scenario: Invalid Mobile Number

    Given User launches BigBasket website
    When User clicks login button
    And User enters invalid mobile number
    Then Continue button should remain disabled


  Scenario: Invalid OTP

    Given User launches BigBasket website
    When User clicks login button
    And User enters valid mobile number
    And User clicks continue button
    And User enters invalid OTP manually
    And User clicks verify button
    Then User should not login