
from model.Group import Group
import heapq

class DebtSimplificationService:

    def __init__(self):
        pass

    def simplifyDebts(self, group_class_obj: Group):

        group_all_user_class_obj_list = group_class_obj.getGroupAllMembers()
        group_all_user_balancesheet_class_obj = group_class_obj.getGroupAllUserBalanceSheet()

        # Step 1: Calculate net balances for each user
        userwise_netbalances = {}
        for group_each_user_class_obj in group_all_user_class_obj_list:
            netBalances = 0
            user_balancesheet_class_obj = group_all_user_balancesheet_class_obj.get(group_each_user_class_obj, None)
            if user_balancesheet_class_obj!=None:
                netBalances = sum(user_balancesheet_class_obj.getUserWiseBalanceAmt().values())
            userwise_netbalances[group_each_user_class_obj] = netBalances
            user_balancesheet_class_obj.clearBalance()
        
        # Step 2: Separate creditors and debtors
        creditors = []
        debtors = [] 
        for group_each_user_class_obj in group_all_user_class_obj_list:
            netBalances = userwise_netbalances[group_each_user_class_obj]
            if netBalances > 0:
                heapq.heappush(creditors, (-netBalances, group_each_user_class_obj))
            elif netBalances < 0:
                heapq.heappush(debtors, (netBalances, group_each_user_class_obj))
        print(f"creditors: {creditors}")
        print(f"debtors: {debtors}")

        # Step 3: match and settle
        while creditors and debtors:

            neg_credit, creditor_userclass_obj = heapq.heappop(creditors)
            debit, debtor_userclass_obj = heapq.heappop(debtors)
            credit_amount = -neg_credit
            debit_amount = debit   
            settled = min(credit_amount, -debit_amount)

            # Update balance sheets (both sides)
            group_all_user_balancesheet_class_obj[creditor_userclass_obj].addBalance(debtor_userclass_obj, settled)
            group_all_user_balancesheet_class_obj[debtor_userclass_obj].addBalance(creditor_userclass_obj, -settled)

            # Update net balances
            new_credit = credit_amount - settled
            new_debit = debit_amount + settled
            userwise_netbalances[creditor_userclass_obj] = new_credit
            userwise_netbalances[debtor_userclass_obj] = new_debit

            # Re-add if still unsettled
            if new_credit > 0:
                heapq.heappush(creditors, (-new_credit, creditor_userclass_obj))
            if new_debit < 0:
                heapq.heappush(debtors, (new_debit, debtor_userclass_obj))


            
