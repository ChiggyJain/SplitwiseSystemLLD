
from model.Group import Group

class DebtSimplificationService:

    def __init__(self):
        pass

    def simplifyDebts(self, group_class_obj: Group):
        group_all_user_class_obj_list = group_class_obj.getGroupAllMembers()
        group_userwise_balancesheet_class_obj = group_class_obj.getGroupUserBalanceSheet()
        userwise_netbalances = {}
        for group_each_user_class_obj in group_all_user_class_obj_list:
            netBalances = 0
            
