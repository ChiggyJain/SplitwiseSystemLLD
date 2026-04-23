
from model.User import User
from model.Group import Group
from model.Expenses import Expenses
from service.BalanceSheetService import BalanceSheetService
from factory.SplitStrategyFactory import SplitStrategyFactory
from enums.SplitType import SplitType
from typing import List
import uuid

class ExpenseService:

    def __init__(self, balancesheet_service_class_obj: BalanceSheetService):
        self.balancesheet_service_class_obj = balancesheet_service_class_obj


    def addExpenses(self, expenses_id: str, group_class_obj: Group, description: str, amount: float, paid_by_user_class_obj: User, participants_user_class_obj: List[User], split_type: SplitType, metadata:dict):
        split_strategy_class_obj = SplitStrategyFactory.getStrategy(split_type)
        participant_user_split_list = split_strategy_class_obj.split(amount, participants_user_class_obj, metadata)
        expenses_class_obj = Expenses(expenses_id, description, amount, paid_by_user_class_obj, participant_user_split_list, split_type)
        group_class_obj.addExpenses(expenses_class_obj)
        self.balancesheet_service_class_obj.updateBalance(group_class_obj, paid_by_user_class_obj, participant_user_split_list)