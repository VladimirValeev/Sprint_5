from selenium.webdriver.common.by import By


# -----------------------------
# Главная страница
# -----------------------------
class MainPageLocators:
    # Кнопка «Войти в аккаунт» (на главной странице)
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

    # Кнопка «Личный Кабинет»
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")

    # Кнопка «Конструктор»
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")

    # Логотип Stellar Burgers — тоже ведёт в Конструктор
    LOGO_BUTTON = (By.XPATH, "//div[contains(@class,'AppHeader_header__logo')]")


# -----------------------------
# Страница логина
# -----------------------------
class LoginPageLocators:
    # Поле Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Поле Пароль
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")

    # Кнопка «Войти»
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")

    # Ссылка «Зарегистрироваться»
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")

    # Ссылка «Восстановить пароль»
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


# -----------------------------
# Страница регистрации
# -----------------------------
class RegisterPageLocators:
    # Поле Имя
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")

    # Поле Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Поле Пароль
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")

    # Кнопка «Зарегистрироваться»
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")

    # Ошибка «Некорректный пароль»
    ERROR_MESSAGE = (By.XPATH, "//p[contains(@class,'input__error')]")

    # Ссылка «Войти» на странице регистрации
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


# -----------------------------
# Страница восстановления пароля
# -----------------------------
class ForgotPasswordLocators:
    # Поле Email (если вдруг потребуется)
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Кнопка «Восстановить»
    RESTORE_BUTTON = (By.XPATH, "//button[text()='Восстановить']")

    # Ссылка «Войти» на странице восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


# -----------------------------
# Конструктор бургеров
# -----------------------------
class ConstructorLocators:
    # Вкладка «Булки»
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::*")

    # Вкладка «Соусы»
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::*")

    # Вкладка «Начинки»
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::*")

    # Кнопка «Оформить заказ» — признак того, что пользователь залогинен
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")


# -----------------------------
# Личный кабинет
# -----------------------------
class ProfileLocators:
    # Кнопка «Профиль»
    PROFILE_BUTTON = (By.XPATH, "//a[text()='Профиль']")

    # Кнопка «История заказов»
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[text()='История заказов']")

    # Кнопка «Выход»
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
