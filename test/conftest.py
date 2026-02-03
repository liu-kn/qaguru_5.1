import pytest
from selene.support.shared import browser

@pytest.fixture(scope="function", autouse=True) #(добавляем что бы автоматически вызвалась фикстура )
def browser_config(): #(Внимание !!! название этой функции не должно быть просто browser , это зарезервированно слово для selene)

    browser.config.base_url = 'https://demoqa.com'
    browser.config.window_width = 1200
    browser.config.window_height = 800

    yield

    browser.quit()


