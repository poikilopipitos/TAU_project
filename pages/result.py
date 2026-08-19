from locators.locators import Locators

class DuckDuckGoResultPage:
    def __init__(self,driver):
        self.driver = driver

    def result_link_titles(self):
        links = self.driver.find_elements(*Locators.RESULT_LINKS)
        titles = [link.text for link in links]
        return titles

    def search_input_value(self):
        search_input = self.driver.find_element(*Locators.SEARCH_INPUT)
        value = search_input.get_attribute("value")
        return value

    def title(self):
        return self.driver.title