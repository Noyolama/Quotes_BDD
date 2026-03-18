from behave import given, when, then
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.quote_page import QuotePage

#Open site
@given('user is on quotes website')
def step_open_site(context):
    context.driver.get("https://quotes.toscrape.com/")
    context.page = QuotePage(context.driver)


@then('quotes should be displayed')
def step_verify_quotes(context):
    quotes = context.page.get_quotes()
    assert len(quotes) > 0


#successful login
@when('user click login link')
def step_click_login(context):
    context.page.click_login()


@when('user enter username')
def step_enter_username(context):
    context.page.enter_username("admin")


@when('user enter password')
def step_enter_password(context):
    context.page.enter_password("admin")


@when('user click login button')
def step_click_login_btn(context):
    context.page.click_login_button()


@then('user should be logged in successfully')
def step_login_success(context):
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located(context.page.LOGOUT_BUTTON)
    )
    assert "Logout" in context.driver.page_source


#logout after successful login
@when('user click on logout button')
def step_click_logout(context):
    context.page.click_logout()


@then('user should be logged out successfully')
def step_logout_success(context):
    WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located(context.page.LOGIN_LINK)
    )
    assert "Login" in context.driver.page_source


#click on love_tag
@when('user clicks on tag "{tag_name}"')
def step_click_tag(context, tag_name):
    context.page.click_tag(tag_name)


@then('quotes related to "{tag_name}" should be displayed')
def step_verify_tag_quotes(context, tag_name):
    quotes = context.page.get_quotes()
    assert len(quotes) > 0


#click on about of author
@when('user clicks on about link')
def step_click_author(context):
    context.page.click_author()


@then('author details page should be displayed')
def step_author_page(context):
    assert "author" in context.driver.current_url

#navigate to next page
@when('user clicks next button')
def step_click_next(context):
    context.page.click_next()


@then('next page quotes should be displayed')
def step_next_page(context):
    quotes = context.page.get_quotes()
    assert len(quotes) > 0
   
