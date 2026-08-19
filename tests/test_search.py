from pages.result import DuckDuckGoResultPage
from pages.search import DuckDuckGoSearchPage


class Test:
    def test_basic_duckduckgo_search(self,driver):

        search_page = DuckDuckGoSearchPage(driver)
        result_page = DuckDuckGoResultPage(driver)
        PHRASE = "panda"

        search_page.load()
        search_page.search(PHRASE)

        #assert PHRASE in result_page.title()

        assert PHRASE == result_page.search_input_value()

        

        for title in  result_page.result_link_titles():
            assert PHRASE.lower() in title.lower()


        assert PHRASE in result_page.title()


        #raise Exception("Incomlete Test")