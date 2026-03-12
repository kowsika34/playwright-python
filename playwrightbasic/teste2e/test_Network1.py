
from email.mime import message, text

from playwright.sync_api import Page
import time

#fakepayload response for orders
fakePayloadOrderResponse ={"data": [], "message": "No Orders"}

#api call from browser --> api call contact server return back response to browser --> browser use that response to render the page html
def intercept_response(route):
    route.fulfill(
        json=fakePayloadOrderResponse
    )
    


def test_Network(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.route("**/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("kowsika.shrimv@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Kowsika0718")
    page.get_by_role("button", name ="Login").click()
    time.sleep(2)
    #view orders
    page.get_by_role("button", name= "ORDERS").click()
    order_text=page.locator(".mt-4").text_content()
    print(order_text)
    time.sleep(2)