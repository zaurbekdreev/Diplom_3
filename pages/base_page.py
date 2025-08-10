import selenium
from functools import wraps
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class BasePage:

    def __init__(self, driver: selenium.webdriver.Firefox):
        self.driver = driver
        self.timeout = 15
        self.wait = WebDriverWait(self.driver, self.timeout)

    @staticmethod
    def wait_for_element_visibility(func):
        @wraps(func)
        def wrapper(self, locator):
            self.wait.until(expected_conditions.visibility_of_element_located(locator))
            return func(self, locator)

        return wrapper

    @staticmethod
    def wait_for_element_presence(func):
        @wraps(func)
        def wrapper(self, locator):
            self.wait.until(expected_conditions.presence_of_element_located(locator))
            return func(self, locator)

        return wrapper

    @staticmethod
    def wait_for_element_clickability(func):
        @wraps(func)
        def wrapper(self, locator):
            self.wait.until(expected_conditions.element_to_be_clickable(locator))
            return func(self, locator)

        return wrapper

    @staticmethod
    def wait_for_element_invisibility(func):
        @wraps(func)
        def wrapper(self, locator):
            self.wait.until(expected_conditions.invisibility_of_element_located(locator))
            return func(self, locator)

        return wrapper

    def open_url(self, url) -> bool:
        """
        :param url: ссылка на ресурс
        :return: статус полной загрузки страницы
        """
        self.driver.get(url)
        return self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def print_current_url(self):
        return self.driver.current_url

    @wait_for_element_visibility
    def find(self, locator):
        return self.driver.find_element(*locator)

    @wait_for_element_presence
    def find_hidden(self, locator):
        return self.driver.find_element(*locator)

    @wait_for_element_invisibility
    def wait_to_disappear(self, locator):
        pass

    @wait_for_element_clickability
    def click(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @wait_for_element_clickability
    def alt_click(self, locator):
        self.find(locator).click()

    def is_element_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0

    def drag_and_drop(self, source_locator, target_locator):
        source_element = self.find(source_locator)
        target_element = self.find(target_locator)
        js_script = """
                    function simulateDragDrop(sourceNode, targetNode) {
                        var EVENT_TYPES = {
                            DRAG_END: 'dragend',
                            DRAG_START: 'dragstart',
                            DROP: 'drop',
                            DRAG_OVER: 'dragover'
                        };
                        function createCustomEvent(type) {
                            var event = new CustomEvent("CustomEvent");
                            event.initCustomEvent(type, true, true, null);
                            event.dataTransfer = {
                                data: {},
                                setData: function(type, val) {
                                    this.data[type] = val;
                                },
                                getData: function(type) {
                                    return this.data[type];
                                }
                            };
                            return event;
                        }
                        function dispatchEvent(node, type, event) {
                            if (node.dispatchEvent) {
                                return node.dispatchEvent(event);
                            }
                            if (node.fireEvent) {
                                return node.fireEvent("on" + type, event);
                            }
                        }
                        var event = createCustomEvent(EVENT_TYPES.DRAG_START);
                        dispatchEvent(sourceNode, EVENT_TYPES.DRAG_START, event);
                        var dropEvent = createCustomEvent(EVENT_TYPES.DROP);
                        dropEvent.dataTransfer = event.dataTransfer;
                        dispatchEvent(targetNode, EVENT_TYPES.DROP, dropEvent);
                        var dragEndEvent = createCustomEvent(EVENT_TYPES.DRAG_END);
                        dragEndEvent.dataTransfer = event.dataTransfer;
                        dispatchEvent(sourceNode, EVENT_TYPES.DRAG_END, dragEndEvent);
                    }
                    simulateDragDrop(arguments[0], arguments[1]);
                """
        self.driver.execute_script(js_script, source_element, target_element)
