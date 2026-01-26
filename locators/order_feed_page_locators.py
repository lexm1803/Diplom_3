from selenium.webdriver.common.by import By

class OrderFeedPageLocators:

    PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Лента заказов')]")
    LOADING_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__P3_V5')]")
    ORDER_ITEM = (By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__2x95r')]")
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened__3ISw4')]//div[contains(@class, 'Modal_modal__container__Wo2l_')]")
    ORDER_MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened__3ISw4')]//div[contains(@class, 'Modal_modal__container__Wo2l_')]//button")
    ORDER_NUMBER_REL = ".//p[contains(@class, 'text_type_digits-default')]"
    ORDER_DATE_REL = ".//p[contains(@class, 'text_type_main-default') and contains(@class, 'text_color_inactive')]"
    ORDER_STATUS_REL = ".//p[contains(@class, 'text_type_main-small')]"
    ORDER_INGREDIENTS_REL = ".//ul[contains(@class, 'OrderHistory_ingrList__FtHXe')]//img"
    ORDER_TOTAL_REL = ".//p[contains(@class, 'text_type_digits-default') and not(contains(@class, 'text_color_inactive'))]"
    TOTAL_ALL_TIME = (By.XPATH, "//p[contains(text(), 'Выполнено за все время:')]/following-sibling::p[contains(@class, 'text_type_digits-large')]")
    TOTAL_TODAY = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня:')]/following-sibling::p[contains(@class, 'text_type_digits-large')]")
    IN_PROGRESS_ORDERS_LIST = (By.XPATH, "//p[contains(text(), 'В работе:')]/following-sibling::ul[contains(@class, 'OrderFeed_orderList__cBvyi')][2]")
    IN_PROGRESS_ORDER_ITEM_REL = ".//li[contains(@class, 'text_type_main-small')]"
    IN_PROGRESS_NUMBER = (By.XPATH, "//p[contains(text(), 'В работе:')]/following-sibling::ul[contains(@class, 'OrderFeed_orderList__cBvyi')][2]/li")
