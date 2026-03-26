from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AboutPage(BasePage):

    TITLE = (AppiumBy.ACCESSIBILITY_ID, "About")

    def is_opened(self):
        # Use visibility check to ensure the screen is fully loaded
        return self.is_visible(self.TITLE)