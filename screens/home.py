class HomePage:
    def __init__(self, page):
        self.page = page
        self.search_button = page.locator('[aria-label="Search (Ctrl+K)"]')
        self.search_input = page.locator('#docsearch-input')

    def navigate(self):
        self.page.goto("https://playwright.dev/")

    def tap_search_button(self):
        self.search_button.click()