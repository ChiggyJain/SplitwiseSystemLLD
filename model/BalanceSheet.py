
from model.User import User

class BalanceSheet:

    def __init__(self):
        self.total_paid = 0
        self.total_expenses = 0
        self.userwise_balanceamt = {}


    def addTotalPaid(self, amount):
        self.total_paid+= amount

    def addTotalExpenses(self, amount):
        self.total_expenses+= amount

    def addBalance(self, user_class_obj: User, amount: float):
        user_balanceamt = self.userwise_balanceamt.get(user_class_obj, 0) + amount
        self.userwise_balanceamt.put(user_class_obj, user_balanceamt)
        if user_balanceamt==0:
            self.userwise_balanceamt.pop(user_class_obj)
    
    def clearBalance(self):
        self.userwise_balanceamt.clear()

    def print(self, user_class_obj: User):
        pass