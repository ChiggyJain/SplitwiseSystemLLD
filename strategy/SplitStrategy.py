
from abc import ABC, abstractmethod
from typing import List
from model.User import User

class SplitStrategy(ABC):
    @abstractmethod
    def split(self, totalAmount: float, participant_user_class_obj_list: List[User], metadata:dict):
        pass