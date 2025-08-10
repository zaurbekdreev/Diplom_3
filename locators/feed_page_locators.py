from selenium.webdriver.common.by import By


class FeedPageLocators:
    ORDER_NOT_READY = By.XPATH, '//ul[contains(@class, "orderListReady")]/li[contains(@class, "text_type_digits")]'
    LAST_ORDER = By.XPATH, '//ul[contains(@class, "OrderFeed_list__OLh59")]/li[1]'
    FIRST_ORDER_IN_LIST = By.XPATH, '//div[contains(@class, "OrderFeed_contentBox")]/ul/li[1]/a[contains(@href, "/feed/")]'
    ORDER_CARD_DETAILS_OPENED = By.XPATH, '//section[contains(@class, "modal_opened")]//div[contains(@class, "modal__container")]'
    ORDER_CARD_DETAILS_CLOSE_BUTTON = By.XPATH, '//section[contains(@class, "modal_opened")]//button[contains(@class, "Modal_modal")]'
    ORDERS_COUNTER_TOTAL = By.XPATH, '//p[contains(text(), "Выполнено за все время")]/following-sibling::p'
    ORDERS_COUNTER_TODAY = By.XPATH, '//p[contains(text(), "Выполнено за сегодня")]/following-sibling::p'
