import token
from urllib import response

from playwright.sync_api import Playwright
orderPayLoad = {"orders": [{"country": "India", "productOrderedId": "6960eae1c941646b7a8b3ed3"}]}

class APIBase2:
  #login-token
  def logintoken(self,playwright:Playwright,user_credentials):
    user_Email = user_credentials["UserEmail"]
    user_Password = user_credentials["UserPassword"]  #extract the data 
    api_request_context=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    response= api_request_context.post("/api/ecom/auth/login",
                                       data={"userEmail": user_Email, "userPassword": user_Password}
                                             )
    assert response.status == 200
    print(response.json()) 
    responsebody = response.json()
    return responsebody["token"]

  def ordercreate(self, playwright: Playwright, user_credentials):
    token1 = self.logintoken(playwright, user_credentials)
    api_request_context=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
    response= api_request_context.post("/api/ecom/order/create-order", 
                             data=orderPayLoad,
                             headers={"Authorization": token1,
                                      "Content-Type":"application/json"
                                    })
    

    print(response.json())
    response_body = response.json()
    orderId = response_body["orders"][0]
    return orderId
  
    
