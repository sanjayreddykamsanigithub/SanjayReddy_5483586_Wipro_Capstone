Feature: BigBasket Positive Test Cases

  Scenario: Valid Login

    Given User launches BigBasket website
    When User clicks login button
    And User enters valid mobile number
    And User clicks continue button
    And User enters OTP manually
    And User clicks verify button
    Then User should login successfully


  Scenario: Add Product To Basket

    Given User logged into BigBasket
    When User opens Shop By Category
    And User selects Beauty And Hygiene
    And User selects Skin Care
    And User selects Body Care
    And User opens Brand Filter
    And User selects Dove checkbox
    And User adds product to basket
    Then Product should add successfully


  Scenario: Open Basket Successfully

    Given User logged into BigBasket
    When User opens Shop By Category
    And User selects Beauty And Hygiene
    And User selects Skin Care
    And User selects Body Care
    And User opens Brand Filter
    And User selects Dove checkbox
    And User adds product to basket
    And User opens basket
    Then Basket page should display successfully


  Scenario: Increment Product Quantity Successfully

    Given User logged into BigBasket
    When User opens Shop By Category
    And User selects Beauty And Hygiene
    And User selects Skin Care
    And User selects Body Care
    And User opens Brand Filter
    And User selects Dove checkbox
    And User adds product to basket
    And User opens basket
    And User increments product quantity
    Then Product quantity should increment successfully