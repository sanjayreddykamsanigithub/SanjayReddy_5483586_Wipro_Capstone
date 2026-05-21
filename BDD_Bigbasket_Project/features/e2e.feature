Feature: BigBasket End To End Flow

Scenario: Complete Beauty And Hygiene Checkout Flow

    Given User launches BigBasket website
    When User clicks login button
    And User enters valid mobile number
    And User clicks continue button
    And User enters OTP manually
    And User clicks verify button
    Then User should login successfully

    When User opens Shop By Category
    And User selects Beauty And Hygiene
    And User selects Skin Care
    And User selects Body Care
    And User opens Brand Filter
    And User selects Dove checkbox
    And User adds product to basket
    And User opens basket
    And User increments product quantity
    And User proceeds to checkout
    Then Checkout page should display