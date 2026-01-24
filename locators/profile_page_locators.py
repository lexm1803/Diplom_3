from selenium.webdriver.common.by import By 


class ProfilePageLocators:
    
    PROFILE_LINK = (By.XPATH, "//a[contains(@href, '/account/profile') and contains(., 'Профиль')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button__14Yp3') and contains(., 'Выход')]")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(@href, '/account/order-history') and contains(., 'История заказов')]")
    HYSTORY_ORDERS_LINK_ACTIVE = (By.XPATH, '//a[contains(@class, "active") and text()="История заказов"]')
    PROFILE_NAME = (By.XPATH, '//ul[contains(@class, "Profile_profileList__3vTor")]//li[1]//input')
    PROFILE_EMAIL = (By.XPATH, '//ul[contains(@class, "Profile_profileList__3vTor")]//li[2]//input')
    LOADING_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")
    ORDER_ITEM = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__2x95r')]")
    ORDER_NUMBER_REL = ".//p[contains(@class, 'text_type_digits-default')]"
    ORDER_DATE_REL = ".//p[contains(@class, 'text_type_main-default') and contains(@class, 'text_color_inactive')]"
    ORDER_STATUS_REL = ".//p[contains(@class, 'text_type_main-small')]"
    ORDER_INGREDIENTS_REL = ".//ul[contains(@class, 'OrderHistory_ingrList__FtHXe')]//img"
    ORDER_TOTAL_REL = ".//p[contains(@class, 'text_type_digits-default') and not(contains(@class, 'text_color_inactive'))]"
