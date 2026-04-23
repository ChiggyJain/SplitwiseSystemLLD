
from typing import List
from model.User import User
from model.Split import Split
from strategy.SplitStrategy import SplitStrategy

class EqualSplitStrategy(SplitStrategy):
    
    def __init__(self):
        pass

    def split(self, totalAmount: float, participant_user_class_obj_list: List[User], metadata:dict):
        each_participant_user_share_amount = totalAmount/len(participant_user_class_obj_list)
        participant_user_split_list = []
        for each_participant_user_class_obj in participant_user_class_obj_list:
            participant_user_split_list.append(Split(each_participant_user_class_obj, each_participant_user_share_amount))
        return participant_user_split_list