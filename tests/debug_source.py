from drivers.driver_factory import create_driver
driver = create_driver()

print(driver.page_source)

driver.quit()
