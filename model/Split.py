
from model.User import User

class Split:

    def __init__(self, participant_user_class_obj: User, amount: float):
        self.participant_user_class_obj = participant_user_class_obj
        self.amount = amount

    def getParticipantUser(self):
        return self.participant_user_class_obj

    def getParticipantUserAmount(self):
        return self.amount