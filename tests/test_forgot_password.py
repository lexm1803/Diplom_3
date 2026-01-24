import allure
from pages.login_page import LoginPage
from pages.forgot_page import ForgotPasswordPage
from pages.reset_page import ResetPasswordPage


@allure.feature('Восстановление пароля')
class TestForgotPassword:

    @allure.title('Переход на страницу восстановления пароля')
    def test_open_forgot_password_page(self, login_page: LoginPage, forgot_page: ForgotPasswordPage):
        
        with allure.step('Открыть страницу авторизации'):
            login_page.open()
            login_page.wait_for_loading_to_hidden()
        
        with allure.step('Проверить, что страница авторизации открыта'):
            assert login_page.is_on_login_page(), 'Страница авторизации не загружена'
        
        with allure.step('Нажать на ссылку "Восстановить пароль"'):
            login_page.click_forgot_password_link()

        with allure.step('Проверить, что страница восстановления пароля открыта'):
            forgot_page.wait_for_loading_to_hidden()
            assert forgot_page.is_on_forgot_password_page(), 'Не осуществлен переход на страницу восстановления пароля'
            
    @allure.title('Ввод почты и клик по кнопке "Восстановить"')
    def test_send_forgot_password_form(self, forgot_page: ForgotPasswordPage, reset_page: ResetPasswordPage, generate_user_info):
        test_user = generate_user_info["email"]

        with allure.step('Открыть страницу "Восстановление пароля"'):
            forgot_page.open()
            forgot_page.wait_for_loading_to_hidden()

        with allure.step('Проверить, что страница восстановления пароля открыта'):
            assert forgot_page.is_on_forgot_password_page(), 'Не осуществлен переход на страницу восстановления пароля'

        with allure.step(f'Ввести адрес почты: {test_user} в поле "Email"'):
            forgot_page.enter_email(test_user)

        with allure.step('Нажать на кнопку "Восстановить"'):
            forgot_page.click_reset_password_button()

        with allure.step('Проверить, что страница сброса пароля открыта'):
            reset_page.wait_for_loading_to_hidden()
            assert reset_page.is_on_reset_password_page(), 'Не осчуществлен переход на страницу сброса пароля'
        
    @allure.title('Клик по кнопке показать/скрыть пароль делает поле активным')
    def test_show_new_password(self, login_page: LoginPage, generate_user_info):
        test_user = generate_user_info["password"]

        with allure.step('Открыть страницу авторизации'):
            login_page.open()
            login_page.wait_for_loading_to_hidden()
        
        with allure.step('Проверить, что страница авторизации открыта'):
            assert login_page.is_on_login_page(), 'Страница авторизации не загружена'

        with allure.step('Ввести пароль в поле ввода "Пароль"'):
            login_page.enter_password(test_user)

        with allure.step('Осуществить клик по иконке "глаз" (показать пароль)'):
            login_page.click_show_password_button()

        with allure.step('Проверить, что поле пароля активно'):
            assert login_page.is_password_fild_active(), 'Поле "Пароль" не активно'
