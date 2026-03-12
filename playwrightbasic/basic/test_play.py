
import playwright
from playwright.sync_api import Page, Playwright, expect

def test_play(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/")
    page.wait_for_timeout(5000)


#this test is to check the playwright shortcut for opening the browser and navigatting to the url
#chromium headlsess mode, 1 single context 
def test_playwrightShortcut(page : Page):
        page.goto("https://www.google.com/")
        page.wait_for_timeout(5000)

def test_corelocators(page : Page):
      page.goto("https://rahulshettyacademy.com/loginpagePractise/")
      page.get_by_label("Username:").fill("rahulshettyacademy")
      page.get_by_label("Password:").fill("Learning@830$3mK2")
      page.get_by_role("combobox").select_option("teach")
      page.locator("#terms").check()
      page.get_by_role(role="link", name="terms").click()
      page.get_by_role(role="button", name="Sign In").click()
      #expect(page.get_by_text("Incorrect username/password")).to_be_visible()
      page.wait_for_timeout(10000)

def test_firefoxbrowser(playwright:Playwright):
      browser = playwright.firefox.launch(headless = False)
      context = browser.new_context()
      page=context.new_page()
      page.goto("https://rahulshettyacademy.com/loginpagePractise/")
      page.get_by_label("Username:").fill("rahulshettyacademy")
      page.get_by_label("Password:").fill("Learning@830$3mK2")
      page.get_by_role("combobox").select_option("teach")
      page.locator("#terms").check()
      page.get_by_role(role="link", name="terms").click()
      page.get_by_role(role="button", name="Sign In").click()
      #expect(page.get_by_text("Incorrect username/password")).to_be_visible()
      page.wait_for_timeout(10000)
