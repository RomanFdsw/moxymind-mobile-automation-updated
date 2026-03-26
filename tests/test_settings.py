from pages.settings_page import SettingsPage
from pages.general_page import GeneralPage
from pages.about_page import AboutPage
from pages.keyboard_page import KeyboardPage


def test_open_about_page(driver):
    settings = SettingsPage(driver)
    settings.open_general()

    general = GeneralPage(driver)
    assert general.is_opened()

    general.open_about()

    about = AboutPage(driver)
    assert about.is_opened()


def test_open_keyboard_page(driver):
    settings = SettingsPage(driver)
    settings.open_general()

    general = GeneralPage(driver)
    assert general.is_opened()

    general.open_keyboard()

    keyboard = KeyboardPage(driver)
    assert keyboard.is_opened()