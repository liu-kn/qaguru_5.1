# test_registration_form.py
from selene import have, be, command


def test_registration_form(browser):
    # Открываем страницу формы (если base_url настроен — путь ок; если нет — подставь полный URL)
    browser.open('https://demoqa.com/automation-practice-form')


    # Заполняем имя/фамилию/email
    browser.element('#firstName').type('Test')
    browser.element('#lastName').type('Testov')
    browser.element('#userEmail').type('test.testov@test.org')

    # Выбираем пол
    browser.all('[name=gender]').element_by(have.value('Male')).element('..').click()

    # Вводим номер телефона
    browser.element('#userNumber').type('1234567890')

    # Выбираем дату рождения через дейтпикер
    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__year-select').type('2000')
    browser.element('.react-datepicker__month-select').type('January')
    browser.element("[aria-label*='January 1st']").click()

    # Вводим предметы (автокомплит)
    browser.element('#subjectsInput').type('Physics').press_enter()
    browser.element('#subjectsInput').type('Maths').press_enter()

    # Выбираем хобби (клик по чекбокс-лейблу по тексту)
    browser.element('#hobbiesWrapper').perform(command.js.scroll_into_view)
    browser.element('label[for="hobbies-checkbox-1"]').click()
    browser.element('label[for="hobbies-checkbox-2"]').click()

    # Загружаем файл (по правилам без переменных)
    browser.element('#uploadPicture').send_keys(r'C:\Users\korol\OneDrive\Рабочий стол\picture.jpg')

    # Вводим адрес
    browser.element('#currentAddress').type('Test address')

    # Выбираем штат и город
    browser.element('#state').click()
    browser.all("[id^='react-select-3-option']").element_by(have.exact_text('NCR')).click()

    browser.element('#city').click()
    browser.all("[id^='react-select-4-option']").element_by(have.exact_text('Delhi')).click()

    # Отправляем форму
    browser.element('#submit').click()

    # Проверяем, что модалка появилась
    browser.element('.modal-content').should(be.visible)

    # Проверяем содержимое результата
    browser.all('.table td:nth-child(2)').should(
        have.texts(
            'Test Testov',
            'test.testov@test.org',
            'Male',
            '1234567890',
            '01 January,2000',
            'Physics, Maths',
            'Sports, Reading',
            'picture.jpg',
            'Test address',
            'NCR Delhi',
        )
    )

    # Закрываем модальное окно
    browser.element('#closeLargeModal').click()

    # Проверяем, что модалка закрыта
    browser.element('.modal-content').should(be.absent)
