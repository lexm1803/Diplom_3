from pages.base_page import BasePage
from locators.base_locators import BaseLocators
from locators.main_pages_locators import MainPageLocators


class MainPage(BasePage):

    URL = 'https://stellarburgers.education-services.ru/'    

    def open(self):
        self.open_page(self.URL)

    def wait_for_loading_to_hidden(self):
        self.wait_for_element_to_hidden(MainPageLocators.LOADER_IMAGE)
    
    def go_to_order_feed(self):
        self.click_js(BaseLocators.HEADER_ORDER_FEED_LINK)

    def is_on_main_page(self):
        return self.is_element_visible(MainPageLocators.TITLE_CONSTRUCTOR_PAGE)

    def get_title(self):
        return self.get_text(MainPageLocators.TITLE_CONSTRUCTOR_PAGE)

    def open_ingredient_modal_by_index(self, category, index):
        locator_map = {
            "buns": MainPageLocators.BUNS_LIST,
            "sauces": MainPageLocators.SAUCES_LIST,
            "fillings": MainPageLocators.FILLINGS_LIST
        }
        elements = self.find_elements(locator_map[category])
        
        if index >= len(elements):
            raise IndexError(f'Индекс {index} выходит за пределы списка категории {category}, длина списка {len(elements)}')
        
        elements[index].click()

    def get_ingredient_modal_details(self):
        return {
            "title": self.get_text(MainPageLocators.INGREDIENT_MODAL_TITLE),
            "name": self.get_text(MainPageLocators.INGREDIENT_MODAL_NAME),
            "calories": self.get_text(MainPageLocators.INGREDIENT_MODAL_CALORIES),
            "proteins": self.get_text(MainPageLocators.INGREDIENT_MODAL_PROTEINS),
            "fats": self.get_text(MainPageLocators.INGREDIENT_MODAL_FATS),
            "carbs": self.get_text(MainPageLocators.INGREDIENT_MODAL_CARBS)
        }

    def closed_ingredient_modal(self):
        self.click_js(MainPageLocators.INGREDIENT_MODAL_CLOSE_BUTTON)

    def button_is_visible(self):
        return self.is_element_visible(MainPageLocators.ORDER_BUTTON)

    def drag_ingredient_to_constructor(self, category, index):
        map = {
            "buns": MainPageLocators.BUNS_LIST,
            "sauces": MainPageLocators.SAUCES_LIST,
            "fillings": MainPageLocators.FILLINGS_LIST
        }
        sourse_locator = map[category]
        sourse_elements = self.find_elements(sourse_locator)
        
        if index >= len(sourse_elements):
            raise IndexError(f'Индекс {index} выходит за пределы списка категории {category}, длина списка {len(sourse_elements)}')
        
        target_locator = MainPageLocators.CONSTRUCTOR_SECTION
        index_sourse_xpath = f'({sourse_locator[1]})[{index+1}]'
        self.drag_and_drop(('xpath', index_sourse_xpath), target_locator)

    def get_ingredient_counted_by_index(self, category, index):
        map = {
            "buns": MainPageLocators.BUNS_LIST,
            "sauces": MainPageLocators.SAUCES_LIST,
            "fillings": MainPageLocators.FILLINGS_LIST
        }
        parent_locator = map[category]
        counter_xpath = f'({parent_locator[1]})[{index + 1}]//p[contains(@class, "counter_counter__num__3nue1")]'
        counter_text = self.get_text(('xpath', counter_xpath))
        return int(counter_text) if counter_text.isdigit() else f'{counter_text} не является числом'

    def click_js_order_button(self):
        self.click_js(MainPageLocators.ORDER_BUTTON)

    def get_order_modal_info(self):
        reel_order_number = self.wait_for_text_not_to_be(MainPageLocators.ORDER_NUMBER, '9999', timeout = 20)
        return {
            "order_number": reel_order_number,
            "title": self.get_text(MainPageLocators.ORDER_MODAL_TITLE),
            "message": self.get_text(MainPageLocators.ORDER_MODAL_MESSAGE),
        }

    def closed_order_modal(self):
        self.click_js(MainPageLocators.ORDER_MODAL_CLOSE_BUTTON)

    def go_to_profile(self):
        self.click_js(BaseLocators.HEADER_PROFILE_BUTTON)
