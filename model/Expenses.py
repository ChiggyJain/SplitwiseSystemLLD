
from model.User import User
from model.Split import Split
from enums.SplitType import SplitType
from typing import List

class Expenses:

    def __init__(self, expenses_id, description: str, amount: str, paid_user_class_obj: User, participant_user_splits: List[Split], split_type: SplitType):
        self.expenses_id = expenses_id
        self.description = description
        self.amount = amount
        self.paid_user_class_obj = paid_user_class_obj
        self.participant_user_splits = participant_user_splits
        self.split_type = split_type

    