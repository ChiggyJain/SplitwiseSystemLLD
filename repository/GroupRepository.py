
from abc import ABC, abstractmethod
from model.Group import Group

class GroupRepository(ABC):
    
    @abstractmethod
    def findById(self, group_id):
        pass

    @abstractmethod
    def save(self, group_class_obj: Group):
        pass
