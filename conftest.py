import pytest
from selenium import webdriver
from selene import browser as selene_browser


@pytest.fixture
def browser():
    selene_browser.config.driver = webdriver.Chrome()
    selene_browser.config.window_width = 1200
    selene_browser.config.window_height = 800

    yield selene_browser

    selene_browser.quit()

