
from repository.GroupRepository import GroupRepository
from service.ExpensesService import ExpenseService
from service.DebtSimplificationService import DebtSimplificationService
from model.User import User
from model.Group import Group
from enums.SplitType import SplitType
from typing import List


class GroupService:

    def __init__(self, group_repository_class_obj: GroupRepository, expense_service_class_obj: ExpenseService, debt_simplification_service_class_obj: DebtSimplificationService):
        self.group_repository_class_obj = group_repository_class_obj
        self.expense_service_class_obj = expense_service_class_obj
        self.debt_simplification_service_class_obj = debt_simplification_service_class_obj


    def getGroupDetails(self, group_id: str):
        return self.group_repository_class_obj.findById(group_id)


    def createGroup(self, group_id: str, group_name: str, participant_user_class_obj_list: List[User]):
        group_class_obj = Group(group_id, group_name)
        for each_participant_user_class_obj in participant_user_class_obj_list:
            group_class_obj.addMember(each_participant_user_class_obj)
        self.group_repository_class_obj.save(group_class_obj)
        return group_id
    
    def addMember(self, group_id: str, user_class_obj: User):
        group_class_obj = self.getGroupDetails(group_id)
        if group_class_obj!=None:
            group_class_obj.addMember(user_class_obj)
        else:
            raise Exception (f"GroupID: {group_id} details not found to add given member")
        
    def addExpenses(self, group_id: str, expenses_id: str, description: str, amount: float, paid_by_user_class_obj: User, participants_user_class_obj_list: List[User], split_type: SplitType, metadata: dict):
        group_class_obj = self.getGroupDetails(group_id)
        if group_class_obj!=None:
            self.expense_service_class_obj.addExpenses(expenses_id, group_class_obj, description, amount, paid_by_user_class_obj, participants_user_class_obj_list, split_type, metadata)
        else:
            raise Exception (f"GroupID: {group_id} details not found to add given expenses")

    def simplifyDebts(self, group_id: str):
        group_class_obj = self.getGroupDetails(group_id)
        if group_class_obj!=None:
            self.debt_simplification_service_class_obj.simplifyDebts(group_class_obj)
        else:
            raise Exception (f"GroupID: {group_id} details not found to simplify the debts")

    def printBalances(self, group_id: str):
        group_class_obj = self.getGroupDetails(group_id)
        if group_class_obj!=None:
            group_all_user_class_obj_list = group_class_obj.getGroupAllMembers()
            for group_each_user_class_obj in group_all_user_class_obj_list:
                user_balancesheet_class_obj = group_class_obj.getGroupUserBalanceSheet(group_each_user_class_obj)
                if user_balancesheet_class_obj!=None:
                    youOwe = 0
                    youGetBack = 0
                    all_balance_amt_list = list(user_balancesheet_class_obj.getUserWiseBalanceAmt().values())
                    for each_balance_amt in all_balance_amt_list:
                        if each_balance_amt<0:
                           youOwe+= -each_balance_amt
                        else:
                            youGetBack+= each_balance_amt
                    print(f"UserName: {group_each_user_class_obj.getUserName()}, TotalPaid: {user_balancesheet_class_obj.getUserPaidTotalAmt()}, TotalExpenses: {user_balancesheet_class_obj.getUserTotalExpenses()}, YouOweTotal: {youOwe}, YouGetTotal: {youGetBack}")
                    for user_class_obj, balanceamt in user_balancesheet_class_obj.getUserWiseBalanceAmt().items():
                        direction = "← get" if balanceamt > 0 else "→ owe"
                        print(f"{direction} {abs(balanceamt):.2f} {user_class_obj.getUserName()}")
                else:
                    print(f"No balancesheet found for UserName: {group_each_user_class_obj.getUserName()}")
        else:
            raise Exception (f"GroupID: {group_id} details not found to print balances")
        
