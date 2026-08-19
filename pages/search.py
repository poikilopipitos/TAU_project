from selenium.webdriver.common.keys import Keys
from config.constants import Urls
from locators.locators import Locators



class DuckDuckGoSearchPage:
    def __init__(self,driver):
        self.driver = driver

    def load(self):
        self.driver.get(Urls.URL)

    def search(self, phrase):

        search_input = self.driver.find_element(*Locators.SEARCH_INPUT_HOME)
        search_input.send_keys(phrase + Keys.RETURN)