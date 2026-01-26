from selenium.webdriver.common.by import By


class MainPageLocators:

    TITLE_CONSTRUCTOR_PAGE = (By.TAG_NAME, "h1")
    ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'button_button__33qZ0') and contains(., 'Оформить заказ')]")
    BUNS_LIST = (By.XPATH, "//h2[contains(text(), 'Булки')]/following-sibling::ul[1]//a[@draggable='true']")
    SAUCES_LIST = (By.XPATH, "//h2[contains(text(), 'Соусы')]/following-sibling::ul[1]//a[@draggable='true']")
    FILLINGS_LIST = (By.XPATH, "//h2[contains(text(), 'Начинки')]/following-sibling::ul[1]//a[@draggable='true']")
    INGREDIENT_MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close__TnseK')]")
    INGREDIENT_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5') and contains(@class, 'Modal_modal__contentBox__sCy8X')]")
    INGREDIENT_MODAL_TITLE = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(., 'Детали ингредиента')]")
    INGREDIENT_MODAL_NAME = (By.XPATH, "//p[contains(@class, 'text_type_main-medium')]")
    INGREDIENT_MODAL_CALORIES = (By.XPATH, "(//li[contains(@class, 'Modal_modal__statsListItem__3twJZ')])[1]//p[contains(@class, 'text_type_main-default')][2]")
    INGREDIENT_MODAL_PROTEINS = (By.XPATH, "(//li[contains(@class, 'Modal_modal__statsListItem__3twJZ')])[2]//p[contains(@class, 'text_type_main-default')][2]")
    INGREDIENT_MODAL_FATS = (By.XPATH, "(//li[contains(@class, 'Modal_modal__statsListItem__3twJZ')])[3]//p[contains(@class, 'text_type_main-default')][2]")
    INGREDIENT_MODAL_CARBS = (By.XPATH, "(//li[contains(@class, 'Modal_modal__statsListItem__3twJZ')])[4]//p[contains(@class, 'text_type_main-default')][2]")
    CONSTRUCTOR_SECTION = (By.CLASS_NAME, "BurgerConstructor_basket__29Cd7")
    ORDER_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal__P3_V5') and not(contains(@class, 'Modal_modal__loading__3534A'))]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'text_type_digits-large')]")
    ORDER_MODAL_TITLE = (By.XPATH, "//p[contains(@class, 'text_type_main-medium') and contains(., 'идентификатор заказа')]")
    ORDER_MODAL_MESSAGE = (By.XPATH, "//p[contains(@class, 'text_type_main-small') and contains(., 'Ваш заказ начали готовить')]")
    ORDER_MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close__TnseK')]")
    LOADER_IMAGE = (By.XPATH, "//img[contains(@class, 'Modal_modal__loading__3534A')]")
