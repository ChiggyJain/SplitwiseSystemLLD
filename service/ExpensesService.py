
from model.User import User
from model.Group import Group
from enums.SplitType import SplitType
from typing import List

class ExpenseService:

    def __init__(self):
        pass


    def addExpenses(self, expenses_id: str, group_class_obj: Group, description: str, amount: float, paid_by_user_class_obj: User, participants_user_class_obj: List[User], split_type: SplitType, metadata):
        pass
