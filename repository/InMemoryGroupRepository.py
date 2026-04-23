
from abc import ABC, abstractmethod
from model.Group import Group
from repository.GroupRepository import GroupRepository

class InMemoryGroupRepository(GroupRepository):
    
    def __init__(self):
        self.groups = {}


    def findById(self, group_id):
        return self.groups.get(group_id, None)

    
    def save(self, group_class_obj: Group):
        self.groups.put(group_class_obj.getGroupId(), group_class_obj)
