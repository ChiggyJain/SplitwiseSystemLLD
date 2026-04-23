
from model.User import User
from model.Split import Split
from enums.SplitType import SplitType
from typing import List

class Expenses:

    def __init__(self, expenses_id: str, description: str, amount: float, paid_user_class_obj: User, participant_user_splits: List[Split], split_type: SplitType):
        self.expenses_id = expenses_id
        self.description = description
        self.amount = amount
        self.paid_user_class_obj = paid_user_class_obj
        self.participant_user_splits = participant_user_splits
        self.split_type = split_type

    
    def getExpensesId(self):
        return self.expenses_id
    
    def getExpensesAmount(self):
        return self.amount
    
    def getExpensesPaidBy(self):
        return self.paid_user_class_obj
    
    def getExpensesParticipantUserSplits(self):
        return self.participant_user_splits
    
    def getExpensesSplitType(self):
        return self.split_type
    