import os

from dotenv import load_dotenv
from appium import webdriver
from appium.options.ios import XCUITestOptions

load_dotenv()


def create_driver():
    options = XCUITestOptions()
    options.platform_name = os.getenv("PLATFORM_NAME", "iOS")
    options.automation_name = os.getenv("AUTOMATION_NAME", "XCUITest")
    options.device_name = os.getenv("DEVICE_NAME", "iPhone 15 Pro")
    options.platform_version = os.getenv("PLATFORM_VERSION", "17.5")
    options.bundle_id = os.getenv("BUNDLE_ID", "com.apple.Preferences")

    driver = webdriver.Remote(
        os.getenv("APPIUM_URL", "http://127.0.0.1:4723"),
        options=options
    )
    return driver