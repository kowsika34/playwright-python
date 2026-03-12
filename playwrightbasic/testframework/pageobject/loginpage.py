from .dashboardpage import DashboardPage

class LoginPage:

    def __init__(self, page):
        self.page = page

    def navigate(self):
       
         self.page.goto("https://rahulshettyacademy.com/client")


    def login(self, userEmail, userPassword):

        self.page.get_by_placeholder("email@example.com").fill(userEmail)
        self.page.get_by_placeholder("enter your passsword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()

        dashboardpage = DashboardPage(self.page)
        return dashboardpage #trurn the object of dashboard page to login page to access the methods of dashboard page in test case
    