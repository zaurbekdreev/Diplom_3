from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
from service import stellar_burgers


class MainPage(BasePage):

    def __init__(self, *args):
        super().__init__(*args)
        self.open_url(stellar_burgers.main)

    def click_on_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR)

    def check_constructor_page_is_open(self):
        return self.print_current_url() == stellar_burgers.constructor

    def click_on_feed(self):
        self.click(MainPageLocators.FEED)

    def check_feed_page_is_open(self):
        return self.print_current_url() == stellar_burgers.feed

    def click_on_login(self):
        self.click(MainPageLocators.ACCOUNT)

    def check_login_page_is_open(self):
        return self.print_current_url() == stellar_burgers.login

    def click_on_ingredient(self):
        self.click(MainPageLocators.INGREDIENT_FIRST_BUN)

    def check_ingredient_window_pops_up(self):
        return bool(self.find(MainPageLocators.INGREDIENT_WINDOW))

    def close_ingredient_window(self):
        self.click(MainPageLocators.INGREDIENT_WINDOW_CLOSE_BUTTON)

    def check_ingredient_window_closed(self):
        return not self.is_element_present(MainPageLocators.INGREDIENT_WINDOW)

    def drag_and_drop_bun(self):
        self.drag_and_drop(MainPageLocators.INGREDIENT_FIRST_BUN, MainPageLocators.BURGER_CONSTRUCTOR_BASKET)

    def check_counter_incremented(self):
        return int(self.find(MainPageLocators.INGREDIENT_FIRST_BUN_COUNTER).text) > 0

    def get_order_number(self):
        return self.find(MainPageLocators.ORDER_NUMBER).text

    def check_order_created(self):
        return bool(self.find(MainPageLocators.ORDER_NUMBER))

    def create_order(self) -> None:
        self.drag_and_drop_bun()
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)
        self.find_hidden(MainPageLocators.ANIMATION_FINISHED)

    def close_order_window(self):
        self.click(MainPageLocators.ORDER_WINDOW_CLOSE_BUTTON)
