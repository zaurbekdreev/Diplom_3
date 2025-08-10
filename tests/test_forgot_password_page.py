import allure


class TestForgotPasswordPage:

    @allure.step('')
    def test_forgot_password_email_input(self, forgot_password_page):
        with allure.step('Вводим электронную почту'):
            forgot_password_page.input_email()
        with allure.step('Нажимаем на кнопку "Восстановить"'):
            forgot_password_page.submit_email()
        with allure.step('Проверяем факт перехода на страницу восстановления пароля'):
            assert forgot_password_page.check_reset_password_page_opened()
