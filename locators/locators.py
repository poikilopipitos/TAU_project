from selenium.webdriver.common.by import By


class Locators:
    SEARCH_INPUT_HOME = (By.CSS_SELECTOR, "input.search-input_searchInput__Avyuh")
    RESULT_LINKS = (By.CSS_SELECTOR, "a.result__a")
    SEARCH_INPUT = (By.ID, "search_form_input")
