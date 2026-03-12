import pytest

#from utils import apibase2
from playwrightbasic.testframework.utils import apibase2
from pytest_bdd import given, scenarios, when, then, parsers

#from playwrightbasic.Utils.apiBase import apibase
from playwrightbasic.testframework.conftest import browserInstance
#from playwrightbasic.testframework.pageobject import dashboardpage
from playwrightbasic.testframework.pageobject.loginpage import LoginPage

# in test_bdd_steps.py
scenarios('../features/ordertransction.feature')

@pytest.fixture
def shared_data():
    return {}


@given(parsers.parse('place the item order with {username} and {password}'))
def place_item_order(playwright, username, password, shared_data):
    
    user_credentials ={}
    user_credentials["UserEmail"] = username
    user_credentials["UserPassword"] = password

    apibase1=apibase2.APIBase2()
    orderId = apibase1.ordercreate(playwright,user_credentials)

    shared_data['order_id'] = orderId

@given("the user is on landing page")
def user_on_landing_page(browserInstance, shared_data):

    loginpage = LoginPage(browserInstance) 
    
    loginpage.navigate()
    
    shared_data ['login_page'] = loginpage #calling the loginpage and storing in shared data to access in other steps

@when(parsers.parse('I login to portal with {username} and {password}')) #parameterize the username and password to access the log
def loigin_portal(username, password, shared_data):       #calling the login page from shared data to access the login function
        
    loginpage = shared_data['login_page']
    
    dashboardpage = loginpage.login(username,password)

    shared_data ['dashboard_page'] = dashboardpage

@when('navigate to orders page')
def navigate_the_page(shared_data):

    dashboardpage = shared_data ['dashboard_page']
    
    orderhistorypage= dashboardpage.select_order_navigate_link()
    
    shared_data ['orderhistory_page'] = orderhistorypage

@when('select the orderId')
def select_order_id(shared_data):

    orderhistorypage = shared_data ['orderhistory_page']  #import from shared data to access the order history page not an orderhistory page
    
    orderId = shared_data['order_id']
    order_details_page = orderhistorypage.get_order_details(orderId)

    shared_data ['order__details_page'] = order_details_page

    
@then('order message is successfully displayed')
def order_message_displayed(shared_data):

    order_details_page = shared_data ['order__details_page']
    
    Orderdetailspage = order_details_page.view_message()




