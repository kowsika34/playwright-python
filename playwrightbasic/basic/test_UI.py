
from playwright.sync_api import Page, expect

def test_UIvalidation(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role(role="link", name="terms").click()
    page.get_by_role(role="button", name="Sign In").click()
    #expect(page.get_by_text("Incorrect username/password")).to_be_visible()
    iphoneloactor = page.locator("app-card").filter(has_text="iphone X")
    iphoneloactor.get_by_role("button").click()
    Nokialoacator = page.locator("app-card").filter(has_text="Nokia Edge")
    Nokialoacator.get_by_role("button").click()
    page.get_by_text(" Checkout").click()
    expect(page.locator("(//h4[@class='media-heading'])")).to_have_count(2)

def test_childwindow(page:Page):

    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newPage_info:
        page.locator(".blinkingText").click() #new page
        childpage = newPage_info.value
        text= childpage.locator(".red").text_content()
        print(text)
        word = text.split("at") #0-->please 1-->email
        email =word[1].strip().split(" ")[0]# Remove leading/trailing whitespace
        print(email)
        assert email == "mentor@rahulshettyacademy.com"

    page.wait_for_timeout(10000)