from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class KeyboardPage(BasePage):

    TITLE = (AppiumBy.ACCESSIBILITY_ID, "Keyboards")

    def is_opened(self):
        # Ensure element is visible to confirm correct screen state
        return self.is_visible(self.TITLE)