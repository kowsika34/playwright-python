
import time
from playwright.sync_api import Playwright, expect

from playwrightbasic.Utils.apiBase import apibase

def test_e2e_ecommerce(playwright:Playwright):
    browser = playwright.chromium.launch(headless = False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client")
    time.sleep(2)

    #order ID-->order
    apibase1=apibase()
    orderId = apibase1.ordercreate(playwright)

    #login
    page.get_by_placeholder("email@example.com").fill("kowsika.shrimv@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kowsika0718")
    page.get_by_role("button", name ="Login").click()
    time.sleep(2)
    #view orders
    page.get_by_role("button", name= "ORDERS").click()

    #orders history ---> order ID
    row= page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button", name= "View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    time.sleep(2)
    context.close()




