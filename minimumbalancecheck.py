#Q3. Bank Account – Minimum Balance Check
#Create a class BankAccount storing:
#account holder name
#current balance
#Task:
#Make methods to:
#deposit money
#withdraw money
#but withdrawal should not allow balance to go below 500
class BankAccount:
    def __init__(self,holder_name,current_balance ):
        self.holder_name=holder_name
        self.current_balance=current_balance
    def  BalanceCheck(self):
        deposit_money=int(input())
        b=self.current_balance+deposit_money
        withdraw_money=int(input())
        left_money=b-withdraw_money
        #return b,left_money
        if left_money<500:
            return b
        else:
            print("Cannot withdraw! Minimum balance 500 needed.")
            return left_money
        
Bal=BankAccount("Mehak",100)
print(Bal.holder_name,Bal.BalanceCheck())        
            
