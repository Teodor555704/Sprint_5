from selenium.webdriver.common.by import By


class Locators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON_ON_MAIN = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")

    # Кнопка «Личный кабинет» в шапке сайта
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        "//*[contains(text(), 'Личный Кабинет') or contains(text(), 'Личный кабинет')]",
    )

    # Кнопка «Конструктор» в шапке сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//*[contains(text(), 'Конструктор')]")

    # Логотип Stellar Burgers в шапке
    LOGO = (By.XPATH, "//*[contains(@class, 'AppHeader_header__logo')]")

    # Ссылка «Зарегистрироваться» на странице входа
    REGISTER_LINK = (By.XPATH, "//a[contains(text(), 'Зарегистрироваться')]")

    # Ссылка «Восстановить пароль» на странице входа
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Восстановить пароль')]")

    # Ссылка «Войти» на странице регистрации и восстановления пароля
    LOGIN_LINK_FROM_FORM = (By.XPATH, "//a[contains(text(), 'Войти')]")

    # Кнопка «Зарегистрироваться» в форме регистрации
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")

    # Кнопка «Войти» в форме входа
    SUBMIT_LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")

    # Заголовок «Вход» на странице входа
    LOGIN_PAGE_HEADING = (By.XPATH, "//h2[contains(text(), 'Вход')]")

    # Заголовок «Регистрация» на странице регистрации
    REGISTER_PAGE_HEADING = (By.XPATH, "//h2[contains(text(), 'Регистрация')]")

    # Поле «Имя» в форме регистрации
    NAME_INPUT = (By.XPATH, ".//*[text()='Имя']/following-sibling::input")

    # Поле «Email» в формах регистрации и входа
    EMAIL_INPUT = (By.XPATH, ".//*[text()='Email']/following-sibling::input")

    # Поле «Пароль» в формах регистрации и входа
    PASSWORD_INPUT = (By.XPATH, ".//*[text()='Пароль']/following-sibling::input")

    # Сообщение об ошибке при некорректном пароле
    PASSWORD_ERROR_MESSAGE = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")

    # Кнопка «Выйти» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//*[contains(@class, 'Account_button')]")

    # Кнопка «Оформить заказ» (появляется после успешного входа)
    MAKE_ORDER_BUTTON = (By.XPATH, "//button[contains(., 'Оформить заказ')]")

    # Вкладка «Булки» в конструкторе (используется в тестах перехода по табам)
    TAB_BUNS = (By.XPATH, "//span[contains(text(), 'Булки')]")

    # Вкладка «Соусы» в конструкторе (используется в тестах перехода по табам)
    TAB_SAUCES = (By.XPATH, "//span[contains(text(), 'Соусы')]")

    # Вкладка «Начинки» в конструкторе (используется в тестах перехода по табам)
    TAB_FILLINGS = (By.XPATH, "//span[contains(text(), 'Начинки')]")

    # Активная вкладка конструктора (общая проверка для всех трёх разделов)
    ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")