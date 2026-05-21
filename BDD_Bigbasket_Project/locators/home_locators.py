from selenium.webdriver.common.by import By


class HomeLocators:

    SHOP_CATEGORY = (
        By.XPATH,
        "//button[contains(.,'Shop by')]"
    )

    BEAUTY_HYGIENE = (
        By.XPATH,
        "//a[contains(.,'Beauty')]"
    )

    SKIN_CARE = (
        By.XPATH,
        "//a[contains(.,'Skin Care')]"
    )

    BODY_CARE = (
        By.XPATH,
        "//a[contains(.,'Body Care')]"
    )

    BRANDS_FILTER = (
        By.XPATH,
        "//span[contains(.,'Brand')]"
    )

    DOVE_CHECKBOX = (
        By.XPATH,
        "//label[contains(.,'Dove')]"
    )

    ADD_BUTTON = (
        By.XPATH,
        "(//button[contains(.,'Add')])[1]"
    )

    BASKET_BUTTON = (
        By.XPATH,
        "//span[contains(.,'Item')]"
    )

    INCREMENT_BUTTON = (
        By.XPATH,
        "//button[contains(@id,'increment')]"
    )

    CHECKOUT_BUTTON = (
        By.XPATH,
        "//button[contains(.,'Checkout')]"
    )