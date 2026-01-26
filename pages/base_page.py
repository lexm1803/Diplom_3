from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver import ActionChains
from selenium.common.exceptions import (
    TimeoutException,
    ElementClickInterceptedException,
    StaleElementReferenceException,
    WebDriverException
)


class BasePage:

    def __init__(self, driver: WebDriver, timeout = 60, poll_frequency=1):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout, poll_frequency)
        self.actions = ActionChains(driver)
        
    def open_page(self, url):
        self.driver.get(url)

    def click_js(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def find_elements(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))
    
    def find_child_element(self, parent, relative_locator):
        return parent.find_element('xpath', relative_locator)
    
    def find_child_elements(self, parent, relative_locator):
        return parent.find_elements('xpath', relative_locator)

    def wait_for_element_to_hidden(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    def enter_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def is_element_visible(self, locator):
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False
        
    def get_text(self, locator):
        return self.find_element(locator).text
    
    def get_text_from_child(self, parent, relative_locator):
        child = self.find_child_element(parent, relative_locator)
        return child.text.strip()

    def drag_and_drop(self, source_locator, target_locator):
        """
        Выполняет drag-and-drop с помощью нативных событий мыши (работает в Chrome и Firefox)
        """
        script = """
        const source = arguments[0];
        const target = arguments[1];

        // Создаём событие dragstart
        const dragStartEvent = new MouseEvent('dragstart', {
            bubbles: true,
            cancelable: true,
            view: window,
            clientX: source.getBoundingClientRect().left,
            clientY: source.getBoundingClientRect().top
        });
        source.dispatchEvent(dragStartEvent);

        // Создаём событие dragenter
        const dragEnterEvent = new MouseEvent('dragenter', {
            bubbles: true,
            cancelable: true,
            view: window,
            clientX: target.getBoundingClientRect().left,
            clientY: target.getBoundingClientRect().top
        });
        target.dispatchEvent(dragEnterEvent);

        // Создаём событие drop
        const dropEvent = new MouseEvent('drop', {
            bubbles: true,
            cancelable: true,
            view: window,
            clientX: target.getBoundingClientRect().left,
            clientY: target.getBoundingClientRect().top
        });
        target.dispatchEvent(dropEvent);

        // Создаём событие dragend
        const dragEndEvent = new MouseEvent('dragend', {
            bubbles: true,
            cancelable: true,
            view: window,
            clientX: target.getBoundingClientRect().left,
            clientY: target.getBoundingClientRect().top
        });
        source.dispatchEvent(dragEndEvent);
        """
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        self.driver.execute_script(script, source, target)

    def wait_for_text_not_to_be(self, locator, forbidden_text, timeout=15):
        """
        Ждёт, пока текст элемента НЕ станет равным forbidden_text.
        Возвращает актуальный текст, когда условие выполнено.
        """
        def _condition(driver):
            element = driver.find_element(*locator)
            text = element.text.strip()
            return text if text != forbidden_text else False

        try:
            actual_text = WebDriverWait(self.driver, timeout).until(
                lambda d: _condition(d)
            )
            return actual_text
        except TimeoutException:
            current = self.get_text(locator)
            raise TimeoutException(
                f"Текст так и остался '{forbidden_text}' после {timeout} сек. Текущий текст: '{current}'"
            )

    def click(self, locator):
        self.find_element(locator).click()
 
    def get_attribute(self, locator, attribute_name):
        return self.find_element(locator).get_attribute(attribute_name)
    
    def wait_for_element_to_be_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_text_to_be_present(self, locator, text):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))
