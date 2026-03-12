from asyncio import log
import json
import os
import time
import pytest
from playwright.sync_api import Playwright, expect

#from playwrightbasic.Utils.apiBase import apibase
from playwrightbasic.testframework.utils import apibase2
from playwrightbasic.testframework.conftest import user_credentials
from playwrightbasic.testframework.pageobject.loginpage import LoginPage
from playwrightbasic.testframework.pageobject.dashboardpage import DashboardPage
from playwrightbasic.testframework.pageobject.orderdetails import OrderDetailsPage
from playwrightbasic.testframework.pageobject.orderhistory import OrderHistoryPage


#json file -->utill--->access the data in test case
    #file_path = os.path.join(os.path.dirname(__file__), "../data/credentials.json")

with open("playwrightbasic/testframework/data/credentials.json") as f:
        test_data = json.load(f)
        print(test_data)
        user_credentials_list = test_data["user_credentials"]

@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):

    userEmail = user_credentials["UserEmail"]
    userPassword = user_credentials["UserPassword"]
    time.sleep(2)
    
    #order ID-->order
    apibase1=apibase2.APIBase2()
    orderId = apibase1.ordercreate(playwright,user_credentials) #parameter

    #login
    loginpage = LoginPage(browserInstance) #object for login page class , fixture return the page object to the login page class to access
    
    loginpage.navigate()
    
    dashboardpage =loginpage.login(userEmail,userPassword)#parameter

    #dasboard
  
    #dashboardpage = DashboardPage(page) # object for dashboard page class
    
   # dashboardpage= dashboardpage.select_order_navigate_link()

    orderhistorypage= dashboardpage.select_order_navigate_link()

    #orders history ---> order ID
   
    #Orderhistorypage.get_order_details(orderId)
    
    #Orderhistorypage = OrderHistoryPage(page)
    order_details_page = orderhistorypage.get_order_details(orderId)
    
    #order details
    #orderdetailspage = OrderDetailsPage(page)
    Orderdetailspage = order_details_page.view_message()
    
    
    
    #context.close()
