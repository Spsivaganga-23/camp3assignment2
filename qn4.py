class BillingSystem:
    def __init__(self,country_name,language,customer_id,billing_date,amount_outstanding):
        self.country_name=country_name
        self.language=language
        self.customer_id=customer_id
        self.billing_date=billing_date
        self.amount_outstanding=amount_outstanding
    def display_details(self):
        print("Country:",self.country_name)
        print("Language:",self.language)
        print("Customer id:",self.customer_id)
        print("Billing date:",self.billing_date)
        print("Amount outstanding:",self.amount_outstanding)
        print("---------------------------------------------")
objcustomer1 = BillingSystem("USA", "English", 101, "05-08-2026", 350.75)
objcustomer2 = BillingSystem("Japan", "Japanese", 102, "05-08-2026", 550.20)   
objcustomer1.display_details()
objcustomer2.display_details()