from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver, timeout = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.actions = ActionChains(driver)
        
    def open_page(self, url):
        self.driver.get(url)

    def refresh(self):
        self.driver.refresh()

    def go_back(self):
        self.driver.back()

    def find_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def wait_for_element_to_hidden(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    def click(self, locator):
        self.find_visible_element(locator).click()

    def enter_text(self, locator, text):
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)

    def is_element_visible(self, locator):
        try:
            self.find_visible_element(locator)
            return True
        except TimeoutException:
            return False
        
    def get_text(self, locator):
        return self.find_visible_element(locator).text
    
    def get_attribute(self, locator, attribute_name):
        return self.find_visible_element(locator).get_attribute(attribute_name)
    
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_visible_element(source_locator)
        target = self.find_visible_element(target_locator)

        self.actions.drag_and_drop(source, target).perform()

    # Если понадобится
    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_text_to_be_present(self, locator, text):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))
    