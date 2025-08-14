from playwright.sync_api import Page, expect
from screens.home import HomePage

def test_homepage_search_popup_appears(page: Page):
    home_page = HomePage(page)
    home_page.navigate()
    home_page.tap_search_button()
    expect(home_page.search_input).to_be_visible()
