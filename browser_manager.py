from selenium import webdriver

class BrowserManager:
    def __init__(self):
        self.driver = webdriver.Chrome()

    def open_url(self, url):
        self.driver.get(url)

    def close_browser(self):
        self.driver.quit()
