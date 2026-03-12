from .orderdetails import OrderDetailsPage

class OrderHistoryPage:

    def __init__(self,page):
        self.page = page

    
    def get_order_details(self,orderId):

        row= self.page.locator("tr").filter(has_text=orderId)
        row.get_by_role("button", name= "View").click()
        
        order_details_page = OrderDetailsPage(self.page)
        return order_details_page
