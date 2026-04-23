
from typing import List
from model.User import User
from model.Split import Split
from strategy.SplitStrategy import SplitStrategy

class PercentageSplitStrategy(SplitStrategy):
    
    def __init__(self):
        pass

    def split(self, totalAmount: float, participant_user_class_obj_list: List[User], metadata:dict):
        totalPercent = sum(metadata.values(), 0)
        if totalPercent!=100.0:
            raise Exception (f"Total percentage should be 100")
        participant_user_split_list = []
        for each_participant_user_class_obj in participant_user_class_obj_list:
            each_participant_user_share_amount = ((totalAmount * metadata.get(each_participant_user_class_obj, 0))/100)
            participant_user_split_list.append(Split(each_participant_user_class_obj, each_participant_user_share_amount))
        return participant_user_split_list