from email.mime import message, text

from playwright.sync_api import Page, Playwright, expect
import time

from playwrightbasic.Utils import apiBase

#fakepayload response for orders
fakePayloadOrderResponse ={"data": [], "message": "No Orders"}

#api call from browser --> api call contact server return back response to browser --> browser use that response to render the page html
def intercept_request(route):
    route.continue_( url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=69a9b110415d779f9b5b0f7d"
       
    )
    


def test_Network(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=", intercept_request)
    page.get_by_placeholder("email@example.com").fill("kowsika.shrimv@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kowsika0718")
    page.get_by_role("button", name ="Login").click()
    time.sleep(2)
    #view orders
    page.get_by_role("button", name= "ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    time.sleep(2)
   # order_details = page.locator(".blink_me").text_content()
    #print(order_details)


def test_session_storage(playwright:Playwright):
    base = apiBase()
    getToken = base.logintoken(Playwright)
    browser = playwright.chromium.launch(headless=False)
    context =browser.new_context()
    page = context.new_page()
    #Script to set session storage
    page.add.init_script(f"""LocalStorage.setItem('token', '{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name= "ORDERS").click()
    expect(page.get_by_text("Your Orders").to_be_visible())
    time.sleep(2)
