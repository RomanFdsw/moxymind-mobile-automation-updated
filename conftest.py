import pytest
from drivers.driver_factory import create_driver


@pytest.fixture
def driver():
    app_driver = create_driver()
    yield app_driver
    app_driver.quit()

