
from model.User import User

class BalanceSheet:

    def __init__(self):
        self.total_paid = 0
        self.total_expenses = 0
        self.userwise_balanceamt = {}


    def getUserPaidTotalAmt(self):
        return self.total_paid
    
    def getUserTotalExpenses(self):
        return self.total_expenses
    
    def getUserWiseBalanceAmt(self):
        return self.userwise_balanceamt


    def addTotalPaid(self, amount):
        self.total_paid+= amount

    def addTotalExpenses(self, amount):
        self.total_expenses+= amount

    def addBalance(self, user_class_obj: User, amount: float):
        user_balanceamt = self.userwise_balanceamt.get(user_class_obj, 0) + amount
        self.userwise_balanceamt[user_class_obj] = user_balanceamt
        if user_balanceamt==0:
            self.userwise_balanceamt.pop(user_class_obj, None)
    
    def clearBalance(self):
        self.userwise_balanceamt.clear()

    def print(self, user_class_obj: User):
        youOwe = 0.00
        youGetBack = 0.00
        for amount in self.userwise_balanceamt.values():
            if amount<0:
                youOwe+= -amount
            else:
                youGetBack+= amount
        print(f"BalanceSheetOf: {user_class_obj.getUserName()}")
        print(f"TotalYouPaid: {self.total_paid}")
        print(f"TotalExpenses: {self.total_expenses}")
        print(f"TotalYouOwe: {youOwe}")
        print(f"TotalYouGetBack: {youGetBack}")
        for each_user_class_obj, amount in self.userwise_balanceamt.items():
            if amount > 0:
                print(f"You get back {amount} from {each_user_class_obj.getUserName()}")
            elif amount < 0:
                print(f"You owe {-amount} to {each_user_class_obj.getUserName()}")
        print(f"---------------------------\n")
        print(f"---------------------------\n")
