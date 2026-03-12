
from playwright.sync_api import Page, expect
import time

def test_UIChecks(page: Page):
    # placeholder for UI checks
    #Hide /display elemnt placeholder
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name ="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #Alert popup
    page.on("dialog", lambda dialog:dialog.accept()) #async functions
    page.get_by_role("button", name ="Confirm").click()
    time.sleep(5)

    #mouse Hover
    page.locator("#mousehover").hover()
    page.get_by_role("link", name ="Top").click()

    #iframe handling
    pagrFrame = page.frame_locator("#courses-iframe")
    pagrFrame.get_by_role("link", name="All Access plan").click()
    expect(pagrFrame.locator("body")).to_contain_text("Happy Subscibers!")
    time.sleep(5)


    #Webtables
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            pricecolumn = index
            print(f"Price coulumn at index {pricecolumn}")
            break

    ricecolumn = page.locator("tr").filter(has_text="Rice")
    expect(ricecolumn.locator("td").nth(pricecolumn)).to_contain_text("37")

