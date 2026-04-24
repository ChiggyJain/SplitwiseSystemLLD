
from model.User import User
from repository.InMemoryGroupRepository import InMemoryGroupRepository
from service.BalanceSheetService import BalanceSheetService
from service.ExpensesService import ExpenseService
from service.DebtSimplificationService import DebtSimplificationService
from service.GroupService import GroupService
from enums.SplitType import SplitType
import uuid


def Demo():
    
    # creating user model class object
    user_class_obj1 = User(user_id="U1", name="Shubh")
    user_class_obj2 = User(user_id="U2", name="Bob")
    user_class_obj3 = User(user_id="U3", name="Tom")
    user_class_obj4 = User(user_id="U4", name="Jake")

    # repository class object
    inmemorygroup_repository_class_obj = InMemoryGroupRepository()

    # creating service class object
    balancesheet_service_class_obj = BalanceSheetService()
    expense_service_class_obj = ExpenseService(balancesheet_service_class_obj)
    debt_simplification_service_class_obj = DebtSimplificationService()
    group_service_class_obj = GroupService(inmemorygroup_repository_class_obj, expense_service_class_obj, debt_simplification_service_class_obj)

    # creating groups using group service class
    group_id1 = str(uuid.uuid4())
    created_groupId1 = group_service_class_obj.createGroup(group_id1, "Goa-Trip", [user_class_obj1, user_class_obj2, user_class_obj3])
    group_id2 = str(uuid.uuid4())
    created_groupId2 = group_service_class_obj.createGroup(group_id2, "Non-Group Expenses", [user_class_obj1, user_class_obj2, user_class_obj3, user_class_obj4])

    # adding expenses into respective groups
    expensesId1 = str(uuid.uuid4())
    group_service_class_obj.addExpenses(created_groupId1, expensesId1, "Lunch Day-1", 100, user_class_obj1, [user_class_obj1, user_class_obj2], SplitType.EQUAL, {})
    expensesId2 = str(uuid.uuid4())
    group_service_class_obj.addExpenses(created_groupId1, expensesId2, "Lunch Day-2", 100, user_class_obj2, [user_class_obj2, user_class_obj3], SplitType.EQUAL, {})

    # printing the balances
    # group_service_class_obj.simplifyDebts(created_groupId1)
    group_service_class_obj.printBalances(created_groupId1)







Demo()