import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.feature('Проверка основного функционала')
class TestBasicFunc:

    @allure.title('Переход по клику на "Лента заказов" и "Конструктор"')
    def test_order_feed_link(self, autorized_user: MainPage, order_feed_page: OrderFeedPage):
        
        with allure.step('Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()
            
        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()
            
            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'
            assert order_feed_page.get_title() == 'Лента заказов'

    @allure.title('Переход по клику на "Конструктор"')
    def test_order_constructor_link(self, autorized_user: MainPage, order_feed_page: OrderFeedPage):

        with allure.step('Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()
            
        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()

        with allure.step('Переход на страницу "Конструктор"'):
            order_feed_page.go_to_constructor()
            main_page.wait_for_loading_to_hidden()

            assert main_page.is_on_main_page(), 'Не осуществлен переход на страницу "Конструктор"'
            assert main_page.get_title() == 'Соберите бургер'

    @allure.title('Проверка открытия модального окна ингредиента')
    def test_modal_window_ingredient_open(self, autorized_user: MainPage):

        with allure.step('Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Клик по ингредиенту {name_ingredient}'):
            main_page.open_ingredient_modal_by_index('buns', 0)
            main_page.wait_for_loading_to_hidden()
            detail_ing = main_page.get_ingredient_modal_details()
            name_ingredient = detail_ing['name']

            assert detail_ing['title'] == 'Детали ингредиента'
            assert name_ingredient == 'Флюоресцентная булка R2-D3'

    @allure.title('Проверка закрытия модального окна ингредиента')
    def test_modal_window_ingredient_closed(self, autorized_user: MainPage):

        with allure.step('Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Клик по ингредиенту {name_ingredient}'):
            main_page.open_ingredient_modal_by_index('buns', 0)
            main_page.wait_for_loading_to_hidden()

        with allure.step('Закрыть модальное окно ингредиента'):
            main_page.closed_ingredient_modal()
            main_page.wait_for_loading_to_hidden()

            assert main_page.is_on_main_page()


    @allure.title('Оформление заказа')
    def test_add_ingredient_to_order(self, autorized_user: MainPage):

        with allure.step('Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Добавление ингредиента в заказ'):
            main_page.drag_ingredient_to_constructor('buns', 0)
            counter = main_page.get_ingredient_counted_by_index('buns', 0)

        with allure.step('Клик по кнопке "Оформить заказ"'):
            main_page.click_js_order_button()
            main_page.wait_for_loading_to_hidden()
            order = main_page.get_order_modal_info()

        with allure.step('Закрыть модальное окно заказа'):
            main_page.closed_order_modal()
            main_page.wait_for_loading_to_hidden()

            assert main_page.is_on_main_page()
            assert counter == 2, 'Ингредиент не добавлен в заказ'            
            assert order['order_number'].isdigit() 
            assert order['title'] == 'идентификатор заказа'
            assert 'Ваш заказ начали готовить' in order['message']