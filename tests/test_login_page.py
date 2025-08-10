import allure


class TestLoginPage:

    @allure.title('Проверка открытия страницы регистрации')
    def test_open_registration_page(self, login_page):
        with allure.step('Нажимаем на кнопку регистрации'):
            login_page.click_on_registration()
        with allure.step('Убеждаемся, что форма регистрации открыта'):
            assert login_page.check_registration_page_is_open()

    @allure.title('Проверка открытия страницы восстановления пароля')
    def test_open_forgot_password_page(self, login_page):
        with allure.step('Нажимаем на кнопку "Забыл пароль"'):
            login_page.click_on_forgot_password()
        with allure.step('Проверяем, что страница восстановления пароля открыта'):
            assert login_page.check_forgot_password_page_is_open()

    @allure.title('Проверка успешного входа пользователя')
    def test_login(self, login_page):
        with allure.step('Вводим электронную почту'):
            login_page.input_email()
        with allure.step('Вводим пароль'):
            login_page.input_password()
        with allure.step('Подтверждаем вход'):
            login_page.submit()
        with allure.step('Проверяем, что пользователь авторизирован и он переходит в раздел "Конструктор"'):
            assert login_page.check_user_is_authorized()
