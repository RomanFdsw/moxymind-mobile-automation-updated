from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class GeneralPage(BasePage):

    TITLE = (AppiumBy.ACCESSIBILITY_ID, "General")
    ABOUT_CELL = (AppiumBy.ACCESSIBILITY_ID, "About")
    KEYBOARD_CELL = (AppiumBy.ACCESSIBILITY_ID, "Keyboard")

    def is_opened(self):
        # Use visibility check instead of presence to ensure screen is fully rendered
        return self.is_visible(self.TITLE)

    def open_about(self):
        self.tap(self.ABOUT_CELL)

    def open_keyboard(self):
        self.tap(self.KEYBOARD_CELL)