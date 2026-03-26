from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def wait_for(self, locator, timeout=10):
        # Wait until element is present in DOM (basic sync)
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_visible(self, locator, timeout=10):
        # Wait until element is visible (used for user interactions)
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def find(self, locator, timeout=10):
        return self.wait_for(locator, timeout)

    def tap(self, locator, timeout=10):
        try:
            # Using visibility wait to ensure element is interactable
            element = self.wait_for_visible(locator, timeout)
            element.click()
        except Exception as e:
            raise RuntimeError(f"Failed to tap element: {locator}") from e

    def is_visible(self, locator, timeout=5):
        try:
            return self.wait_for_visible(locator, timeout).is_displayed()
        except Exception:
            return False

    def get_text(self, locator, timeout=10):
        try:
            return self.wait_for_visible(locator, timeout).text
        except Exception as e:
            raise RuntimeError(f"Failed to get text from element: {locator}") from e