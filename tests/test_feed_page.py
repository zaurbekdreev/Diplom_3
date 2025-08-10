import allure


class TestFeedPage:

    @allure.title('Проверка нажатия на карточку для просмотра деталей по заказу')
    def test_click_on_order_card(self, open_feed):
        with allure.step('Нажимаем на карточку заказа'):
            open_feed.click_on_order_card_with_details()
        with allure.step('Проверяем, что карточка открылась'):
            assert open_feed.check_order_card_details_opened()

    @allure.title('Проверка закрытия карточки при нажатии на иконку закрытия')
    def test_close_order_card(self, feed_with_open_order_card):
        with allure.step('Нажимаем на иконку закрытия на открытой карточке заказа'):
            feed_with_open_order_card.click_on_order_card_close_button()
        with allure.step('Проверяем, что карточка закрылась'):
            assert feed_with_open_order_card.check_order_card_details_closed()

    @allure.title('Проверка инкремента счетчиков за день и за весь период при создании заказа')
    def test_order_counters_total_and_today(self, authorized_user_places_order):
        with allure.step('Получаем значения до и после совершения заказа'):
            feed_page, counters_before, counters_after = authorized_user_places_order
        with allure.step('Проверяем, что значения счетчиков изменились'):
            assert feed_page.check_counters_incremented(counters_before, counters_after)
