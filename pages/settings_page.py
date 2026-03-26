from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SettingsPage(BasePage):

    GENERAL_CELL = (AppiumBy.ACCESSIBILITY_ID, "General")

    def open_general(self):
        # Navigate from Settings screen to General screen
        self.tap(self.GENERAL_CELL)