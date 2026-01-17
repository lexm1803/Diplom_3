from selenium.webdriver.common.by import By


class MainPageLocators:

    BUNS_SECTION = (By.XPATH, "//h2[text()='Булки']")
    SAUCES_SECTION = (By.XPATH, "//h2[text()='Соусы']")
    TOPPINGS_SECTION = (By.XPATH, "//h2[text()='Начинки']")

    # Первый ингредиент в каждой категории
    FIRST_BUN = (By.XPATH, "//h2[text()='Булки']/following-sibling::ul//a[1]")
    FIRST_SAUCE = (By.XPATH, "//h2[text()='Соусы']/following-sibling::ul//a[1]")
    FIRST_TOPPING = (By.XPATH, "//h2[text()='Начинки']/following-sibling::ul//a[1]")

    # Счётчик использования ингредиента (пример — у первого бургера)
    INGREDIENT_COUNTER = (By.XPATH, "//h2[text()='Булки']/following-sibling::ul//a[1]//p[contains(@class, 'counter_counter__num')]")

    # Конструктор (целевая область для drag-and-drop)
    CONSTRUCTOR_AREA = (By.CSS_SELECTOR, "section.BurgerConstructor_basket__29Cd7")

    # Кнопка оформления заказа (для залогиненного пользователя)
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Модальное окно деталей ингредиента
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]//button")