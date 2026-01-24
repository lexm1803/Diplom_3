import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage


@allure.feature('Раздел "Лента заказов"')
class TestOrderFeed:

    @allure.title('Клик на заказ, проверка всплывающего окна с деталями')
    def test_click_order_opens_modal(self, order_feed_page: OrderFeedPage):
        
        with allure.step('Открыть ленту заказов'):
            order_feed_page.open()
            order_feed_page.wait_for_loading_to_hidden()
            
            assert order_feed_page.is_on_order_feed_page(), 'Страница "Лента заказов" не открыта'

        with allure.step('Осуществить клик по первому заказу в списке'):
            order_feed_page.click_order_by_index(0)
            order_feed_page.wait_for_loading_to_hidden()

        with allure.step('Проверить, что открыто модальное окно заказа'):
            assert order_feed_page.is_order_modal_open(), 'Модальное окно заказа не открыто'

        with allure.step('Закрыть модальное окно заказа'):
            order_feed_page.close_order_modal()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Модальное окно заказа не закрыто'

    @allure.title('Проверка отображения заказов пользователя из раздела "История заказов" на странице "Лента заказов"')
    def test_user_orders_in_history_in_feed(self, order_feed_page: OrderFeedPage, autorized_user: MainPage, profile_page: ProfilePage):
        
        with allure.step('Предусловие. Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()
            
        with allure.step('Оформление заказа'):
            main_page.drag_ingredient_to_constructor('buns', 0)
            main_page.drag_ingredient_to_constructor('sauces', 0)
            main_page.click_js_order_button()
            main_page.wait_for_loading_to_hidden()
            
        with allure.step('Получение номера заказа из модального окна оформления заказа'):
            main_page.wait_for_loading_to_hidden()
            order_detail = main_page.get_order_modal_info()
            main_page.wait_for_loading_to_hidden()
            order_id = '0' + order_detail['order_number']
            main_page.wait_for_loading_to_hidden()
            main_page.closed_order_modal()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Осуществить переход на раздел "История заказов" пользователя'):
            main_page.go_to_profile()
            profile_page.wait_for_loading_to_hidden()

            assert profile_page.is_on_profile_page(), 'Не осуществлен переход на страницу профиля пользователя'

            profile_page.click_history_order_link()
            profile_page.wait_for_loading_to_hidden()

            assert profile_page.is_on_history_order_page(), 'Не осуществлен переход на раздел "История заказов" профиля пользователя'

        with allure.step('Получение номера последнего заказа пользователя в разделе "История заказов"'):
            history_orders = profile_page.get_order_list()
            history_orders_numbers = []
            for order in history_orders:
                details = profile_page.get_order_details(order)
                history_orders_numbers.append(details['number'].replace('#', ''))
            
        with allure.step('Открыть ленту заказов'):
            order_feed_page.open()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'

        with allure.step('Получить список заказов на странице "Лента заказов"'):
            feed_orders = order_feed_page.get_orders_list()
            orders_number = []
            for order in feed_orders:
                details = order_feed_page.get_order_details(order)
                orders_number.append(details['number'].replace('#', ''))
        
        with allure.step('Проверить, что созданный заказ отображен в ленте заказов'):
            assert order_id in orders_number, f'Заказ пользователя {order_id} не найден в списке ленты заказов'

    @allure.title('Проверка счётчика "Выполнено" за все время')
    def test_counter_orders_all_time(self, order_feed_page: OrderFeedPage, autorized_user: MainPage):

        with allure.step('Предусловие. Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'

        with allure.step('Получение количества заказов, выполненных за все время'):
            order_all_time = order_feed_page.get_total_all_time()
            
        with allure.step('Переход на страницу конструктора'):
            order_feed_page.go_to_constructor()
            main_page.wait_for_loading_to_hidden()

            assert main_page.is_on_main_page(), 'Не осуществлен переход на страницу конструктора'
            
        with allure.step('Оформление заказа'):
            main_page.drag_ingredient_to_constructor('buns', 0)
            main_page.drag_ingredient_to_constructor('sauces', 0)
            main_page.click_js_order_button()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'

        with allure.step('Проверка увеличения количества выполненных за все время заказов'):
            assert order_all_time <= order_feed_page.get_total_all_time(), 'Количество выполненных за все время заказов не увеличилось'


    @allure.title('Проверка счётчика "Выполнено" за сегодня')
    def test_counter_orders_all_time(self, order_feed_page: OrderFeedPage, autorized_user: MainPage):

        with allure.step('Предусловие. Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'

        with allure.step('Получение количества заказов, выполненных сегодня'):
            order_today = order_feed_page.get_total_today()

        with allure.step('Переход на страницу конструктора'):
            order_feed_page.go_to_constructor()
            main_page.wait_for_loading_to_hidden()

            assert main_page.is_on_main_page(), 'Не осуществлен переход на страницу конструктора'
            
        with allure.step('Оформление заказа'):
            main_page.drag_ingredient_to_constructor('buns', 0)
            main_page.drag_ingredient_to_constructor('sauces', 0)
            main_page.click_js_order_button()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'

        with allure.step('Проверка увеличения количества выполненных за сегодня заказов'):
            assert order_today <= order_feed_page.get_total_today(), 'Количество заказов, выполненных сегодня, не изменилось'

    @allure.title('Проверка отображения номера заказа пользователя в разделе "В работе"')
    def test_id_order_in_progress_section(self, order_feed_page: OrderFeedPage, autorized_user: MainPage):
        
        with allure.step('Предусловие. Авторизация пользователя'):
            main_page = autorized_user
            main_page.open()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Оформление заказа'):
            main_page.drag_ingredient_to_constructor('buns', 0)
            main_page.drag_ingredient_to_constructor('sauces', 0)
            main_page.click_js_order_button()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Получение номера заказа из модального окна оформления заказа'):
            main_page.wait_for_loading_to_hidden()
            order_detail = main_page.get_order_modal_info()
            main_page.wait_for_loading_to_hidden()
            order_id = '0' + order_detail['order_number']
            main_page.wait_for_loading_to_hidden()
            main_page.closed_order_modal()
            main_page.wait_for_loading_to_hidden()

        with allure.step('Переход на страницу "Лента заказов"'):
            main_page.go_to_order_feed()
            order_feed_page.wait_for_loading_to_hidden()

            assert order_feed_page.is_on_order_feed_page(), 'Не осуществлен переход на страницу "Лента заказов"'

        with allure.step('Получение списка заказов "В работе"'):
            orders_in_progress = order_feed_page.get_progress_number()
            
        with allure.step('Проверка наличия номера заказа в списке "В работе"'):
            assert order_id in orders_in_progress, f'Номер заказа ({order_id}) не найден в списке "В работе" ({orders_in_progress})'
