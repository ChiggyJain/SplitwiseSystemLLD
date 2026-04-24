
from model.Group import Group
from model.User import User
from model.Split import Split
from typing import List

class BalanceSheetService:

    def __init__(self):
        pass

    def updateBalance(self, group_class_obj: Group, paid_by_user_class_obj: User, participant_user_split_list: List[Split]):
        totalAmount = sum(
            each_participant_user_split_class_obj.getParticipantUserAmount()
            for each_participant_user_split_class_obj in participant_user_split_list
        )
        group_class_obj.getGroupUserBalanceSheet(paid_by_user_class_obj).addTotalPaid(totalAmount)
        for each_participant_user_split_class_obj in participant_user_split_list:
            user_class_obj = each_participant_user_split_class_obj.getParticipantUser()
            user_amount = each_participant_user_split_class_obj.getParticipantUserAmount()
            group_class_obj.getGroupUserBalanceSheet(user_class_obj).addTotalExpenses(user_amount)
            if user_class_obj!=paid_by_user_class_obj:
                group_class_obj.getGroupUserBalanceSheet(user_class_obj).addBalance(paid_by_user_class_obj, -user_amount)
                group_class_obj.getGroupUserBalanceSheet(paid_by_user_class_obj).addBalance(user_class_obj, user_amount)

