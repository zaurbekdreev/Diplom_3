import allure


class TestMainPage:

    @allure.title('Проверка открытия страницы "Конструктор"')
    def test_open_constructor_page(self, main_page):
        with allure.step('Нажимаем на вкладку конструктор'):
            main_page.click_on_constructor()
        with allure.step('Проверяем, что переход на страницу конструктора'):
            assert main_page.check_constructor_page_is_open()

    @allure.title('Проверка открытия страницы заказов')
    def test_open_feed_page(self, main_page):
        with allure.step('Нажимаем на вкладку просмотра заказов'):
            main_page.click_on_feed()
        with allure.step('Проверяем, что страница с заказами открыта'):
            assert main_page.check_feed_page_is_open()

    @allure.title('Проверка открытия страницы личного кабинета')
    def test_open_account_page(self, main_page):
        with allure.step('Нажимаем на кнопку "личный кабинет"'):
            main_page.click_on_login()
        with allure.step('Проверяем, что страница личного кабинета открыта'):
            assert main_page.check_login_page_is_open()

    @allure.title('Проверка открытия окна с информацией о ингредиенте')
    def test_click_on_ingredient(self, main_page):
        with allure.step('Нажимаем на карточку ингредиента'):
            main_page.click_on_ingredient()
        with allure.step('Проверяем что карточка открыта'):
            assert main_page.check_ingredient_window_pops_up()

    @allure.title('Проверка закрытия окна с информацией о ингредиенте')
    def test_close_ingredient_window(self, opened_ingredient_window):
        with allure.step('Получаем открытую карточку ингредиента и нажимаем на иконку закрытия'):
            opened_ingredient_window.close_ingredient_window()
        with allure.step('Проверяем что карточка закрыта'):
            assert opened_ingredient_window.check_ingredient_window_closed()

    @allure.title('Проверка счетчика ингредиентов в конструкторе')
    def test_ingredient_counter_incremented(self, main_page):
        with allure.step('Перетаскиваем булку для конфигурации бургера'):
            main_page.drag_and_drop_bun()
        with allure.step('Проверяем, что счетчик бургера сменила с 0 на 2'):
            assert main_page.check_counter_incremented()

    @allure.title('Проверка создания заказа')
    def test_create_order(self, logged_in_user):
        with allure.step('Создаем заказ'):
            logged_in_user.create_order()
        with allure.step('Проверяем, что заказ создан и появляется окно с информацией'):
            assert logged_in_user.check_order_created()
