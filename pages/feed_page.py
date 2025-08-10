from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage
from service import stellar_burgers


class FeedPage(BasePage):

    def __init__(self, *args):
        super().__init__(*args)
        self.open_url(stellar_burgers.feed)

    def click_on_order_card_with_details(self):
        self.click(FeedPageLocators.FIRST_ORDER_IN_LIST)

    def check_order_card_details_opened(self):
        return bool(self.find(FeedPageLocators.ORDER_CARD_DETAILS_OPENED))

    def click_on_order_card_close_button(self):
        self.find(FeedPageLocators.ORDER_CARD_DETAILS_CLOSE_BUTTON).click()

    def check_order_card_details_closed(self):
        return not (self.wait_to_disappear(FeedPageLocators.ORDER_CARD_DETAILS_OPENED))

    def get_counter_before_order(self):
        total_counter = self.find(FeedPageLocators.ORDERS_COUNTER_TOTAL).text
        today_counter = self.find(FeedPageLocators.ORDERS_COUNTER_TODAY).text
        return total_counter, today_counter

    def get_counter_after_order(self):
        total_counter = self.find(FeedPageLocators.ORDERS_COUNTER_TOTAL).text
        today_counter = self.find(FeedPageLocators.ORDERS_COUNTER_TODAY).text
        return total_counter, today_counter

    def check_counters_incremented(self, counters_before, counters_after):
        return counters_before != counters_after
