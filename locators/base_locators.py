from selenium.webdriver.common.by import By


class BaseLocators:

    HEADER_CONSTRUCTOR_LINK = (By.XPATH, "//a[@href='/' and contains(@class, 'AppHeader_header__link')]")
    HEADER_ORDER_FEED_LINK = (By.XPATH, "//a[@href='/feed' and contains(@class, 'AppHeader_header__link')]")
    HEADER_PROFILE_BUTTON = (By.XPATH, "//a[@href='/account' and contains(@class, 'AppHeader_header__link')]")
    