from selenium.webdriver.common.by import By

class QuotePage:
    def __init__(self, driver):
        self.driver = driver

    # Locators
    LOGIN_LINK = (By.XPATH, "//a[text()='Login']")
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.XPATH, "//input[@value='Login']")
    LOGOUT_BUTTON = (By.XPATH, "//a[contains(text(),'Logout')]")
    QUOTES = (By.CLASS_NAME, "quote")
    TAG = (By.XPATH, "//a[@class='tag']")
    AUTHOR = (By.XPATH, "//a[@href='/author/Albert-Einstein']")
    NEXT_BUTTON = (By.XPATH, "//li[@class='next']/a")

    # Actions
    def click_login(self):
        self.driver.find_element(*self.LOGIN_LINK).click()

    def enter_username(self, username):
        self.driver.find_element(*self.USERNAME_FIELD).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(password)

    def click_login_button(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def click_logout(self):
        self.driver.find_element(*self.LOGOUT_BUTTON).click()

    def get_quotes(self):
        return self.driver.find_elements(*self.QUOTES)
    
    def click_tag(self, tag_name):
        self.driver.find_element(By.XPATH, f"//a[text()='{tag_name}']").click()

    def get_quotes(self):
        return self.driver.find_elements(By.CLASS_NAME, "quote")

    def click_author(self):
        self.driver.find_element(*self.AUTHOR).click()

    def click_next(self):
        self.driver.find_element(*self.NEXT_BUTTON).click()
