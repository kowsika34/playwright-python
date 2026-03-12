from .orderhistory import OrderHistoryPage

class DashboardPage:
    
 def __init__(self,page):
        self.page = page
    
 def select_order_navigate_link(self):
    # view orders
    self.page.get_by_role("button", name="ORDERS").click()

    orderhistorypage = OrderHistoryPage(self.page)
    return orderhistorypage