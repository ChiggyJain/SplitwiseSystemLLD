
from model.User import User
from model.Expenses import Expenses
from model.BalanceSheet import BalanceSheet

class Group:

    def __init__(self, group_id: str, group_name: str):
        self.group_id = group_id
        self.group_name = group_name
        self.users = []
        self.expenses = []
        self.userwise_balancesheet = {}
    

    def getGroupId(self):
        return self.group_id
    
    def getGroupName(self):
        return self.group_name
    
    def getGroupAllMembers(self):
        return self.users
    
    def getGroupAllExpenses(self):
        return self.expenses

    
    def getGroupAllUserBalanceSheet(self):
        return self.userwise_balancesheet
    
    def getGroupUserBalanceSheet(self, user_class_obj: User):
        return self.userwise_balancesheet.get(user_class_obj, None)


    def addMember(self, user_class_obj: User):
        self.users.append(user_class_obj)
        self.userwise_balancesheet.setdefault(user_class_obj, BalanceSheet())

    def addExpenses(self, expenses_class_obj: Expenses):
        self.expenses.append(expenses_class_obj)
    

