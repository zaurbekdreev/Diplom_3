import allure


class TestResetPasswordPage:

    @allure.title('Проверка нажатия на кнопку отображения пароля')
    def test_password_toggle_visibility(self, reset_password_page):
        with allure.step('Вводим пароль'):
            reset_password_page.input_password()
        with allure.step('Вводим код из почты'):
            reset_password_page.input_code()
        with allure.step('Нажимаем на кнопку отображения парля'):
            reset_password_page.click_on_password_toggle_visibility()
        with allure.step('Проверяем, что пароль отображается'):
            assert reset_password_page.check_password_is_visible()

    @allure.title('Проверка возможности восстановления пароля')
    def test_password_recovery(self, reset_password_page):
        with allure.step('Вводим пароль'):
            reset_password_page.input_password()
        with allure.step('Вводим код из почты'):
            reset_password_page.input_code()
        with allure.step('Нажимаем на кнопку подтверждения'):
            reset_password_page.submit()
        with allure.step('Проверяем, что получено сообщение о сбросе пароля'):
            assert reset_password_page.check_password_notification_reset()
