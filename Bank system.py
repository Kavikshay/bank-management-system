import csv
import os
from datetime import datetime
class add_account:
    def __init__(self,name,age,balance,account_type):    
        self.name=name                  
        if age <=0:
            raise ValueError('age cant be in zero or negative')
        self._age=age
        if balance <= 0:
            raise ValueError('balance cant be in zero or negative')
        self.account_type=account_type       
        self._balance=balance    
    @property 
    def balance(self):
        return self._balance
    @property
    def age(self):
        return self._age     
    def display(self):
        now=datetime.now().strftime('%Y-%m-%d')
        print(f'\nname:{self.name}\nage:{self.age}\nbalance:{self.balance}\naccount_type:{self.account_type}\n')
        d=input('is it right(yes/no):')
        if d.lower()=='yes':
            try:
                if os.path.exists('demo.csv'):
                    with open('demo.csv','a+',newline='',encoding='utf-8')as file:
                        write=csv.DictWriter(file,fieldnames=['account_id','name','age','balance','account_type','time'])
                        acc_id=1000
                        data={'account_id':acc_id,'name':self.name,'age':self.age,'balance':self.balance,'account_type':self.account_type,'time':now}
                        if os.path.getsize('demo.csv')==0:
                            print('\n data is addad')
                            write.writeheader()
                            write.writerow(data)
                        else:
                            file.seek(0)
                            reader=csv.DictReader(file)                        
                            for row in reader:
                                while int(row["account_id"])==acc_id:
                                    acc_id+=1

                            data={'account_id':acc_id,'name':self.name,'age':self.age,'balance':self.balance,'account_type':self.account_type,'time':now}  
                            write.writerow(data)
                            print('\n data is added')
            except (OSError, ValueError, KeyError) as e:
                print("File/Data error while saving account:", e)
        elif d.lower()=='no':
            return
        else:
            print('wrong choice')

class edit_account:
    @staticmethod
    def deposit(id):
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                data=[]
                found=False
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        if id == int(i['account_id']):
                            current_balance=float(i['balance'])
                            print(current_balance)
                            amount=int(input('enter amount:'))
                            i['balance']=current_balance+amount
                            found=True
                        data.append(i)
                if found:
                    with open('demo.csv','w',newline='',encoding='utf-8')as file:
                        write=csv.DictWriter(file,fieldnames=['account_id','name','age','balance','account_type','time'])
                        write.writeheader()
                        write.writerows(data)
                        print('amount is deposited')
                else:
                    print('id not found enter again')
        except ValueError:
            print("Invalid input! Please enter a valid numeric amount.")
        except OSError as e:
            print("File error:", e)
    @staticmethod
    def withdraw(id):
        if os.path.getsize('demo.csv')==0:
            print('data is empty')
        else:
            data=[]
            found=False
            with open('demo.csv','r',newline='',encoding='utf-8')as file:
                read=csv.DictReader(file)
                for i in read:
                    if id == int(i['account_id']):
                        found=True
                        current_balance=float(i['balance'])
                        print(current_balance)
                        amount=float(input('enter amount:'))
                        if current_balance<amount:
                            print('not enough amount in your account')
                        else:
                            i['balance']=current_balance-amount
                            
                    data.append(i)
            if found:
                with open('demo.csv','w',newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['account_id','name','age','balance','account_type','time'])
                    write.writeheader()
                    write.writerows(data)
                    print('amount is withdrawed')
            else:
                print('id not found enter again')    
    def trans_acc(id):
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                data=[]
                found=False
                sfound=False
                money=0
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        if id == int(i['account_id']):
                            found=True
                            current_balance=float(i['balance'])
                            print(current_balance)
                            amount=float(input('enter amount:'))
                            if amount <=0:
                                print('amount cant be empty')
                            else:
                                money+=amount
                            if current_balance<amount:
                                print('not enough amount in your account')
                            else:
                                i['balance']=current_balance-amount                            
                        data.append(i)                
                    if money!=0:    
                        sid=int(input('enter account id to transfer this amount:'))
                        if id!=sid:
                            for j in data:
                                if sid==int(j['account_id']):
                                    sfound=True
                                    scurrent_balance=float(j['balance'])
                                    j['balance']=scurrent_balance+money        
                if found:
                    if sfound:
                        with open('demo.csv','w',newline='',encoding='utf-8')as file:
                            write=csv.DictWriter(file,fieldnames=['account_id','name','age','balance','account_type','time'])
                            write.writeheader()
                            write.writerows(data)
                            print('amount is transfered')
                    else:
                        print('id not found enter again')
                else:
                    print('id not found enter again')
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
        except OSError as e:
            print("File error:", e)   
    def del_account(id):
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                data=[]
                found=False
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        if id == int(i['account_id']):
                            found=True
                            current_balance=i['balance']
                            if current_balance!=0.0:
                                print('account have money transfer or deposite the money to delete this account')
                        else:
                            data.append(i)
                    if found:
                        with open('demo.csv','w',newline='',encoding='utf-8')as file:
                            write=csv.DictWriter(file,fieldnames=['account_id','name','age','balance','account_type','time'])
                            write.writeheader()
                            write.writerows(data)
                            print('account is deleted')
                    else:
                        print('id not found enter again')
        except (ValueError, OSError) as e:
            print("Error deleting account:", e)

class view_account:
    def acc_balance(id):
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                found=False
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        if id == int(i['account_id']):
                            found=True
                            current_balance=float(i['balance'])
                            print('account current balance:',current_balance)
                            print('account name:',i['name'])
                if found==False:
                    print('account not found')
        except (OSError, KeyError, ValueError) as e:
            print("Error reading account data:", e)

    def display_acc(id):
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                found=False
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        if id == int(i['account_id']):
                            found=True
                            print('account name:',i['name'])
                            print('age:',i['age'])
                            print('account balance:',i['balance'])
                            print('account_type:',i['account_type'])
                            print('created time:',i['time'])
                if found==False:
                    print('account not found')
        except (OSError, KeyError, ValueError) as e:
            print("Error reading account data:", e)

    def see_all_account():
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        print('-----------------------------------------')
                        print('account_id:',i['account_id'])
                        print('account name:',i['name'])
                        print('age:',i['age'])
                        print('account balance:',i['balance'])
                        print('account type:',i['account_type'])
                        print('account created:',i['time'])
                        print("-----------------------------------------")
                        print()
        except (OSError, KeyError, ValueError) as e:
            print("Error reading account data:", e)
class saving:
    @staticmethod
    def interest():
        try:
            if os.path.getsize('demo.csv')==0:
                print('data is empty')
            else:
                found=False
                data=[]
                with open('demo.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    for i in read:
                        datatime=datetime.strptime(i['time'],'%Y-%m-%d')
                        current_date=datetime.now()
                        day_passed=(current_date-datatime).days
                        if day_passed>=365:
                            if i['account_type'].lower()=='savings':
                                found=True
                                current_balance=float(i['balance'])
                                t=day_passed/365
                                interest=current_balance*4*t/100
                                i['balance']=round(current_balance+interest,2)
                        data.append(i)
                if found:
                    with open('demo.csv','w',newline='',encoding='utf-8')as file:
                        write=csv.DictWriter(file,fieldnames=['account_id','name','age','balance','account_type','time'])
                        write.writeheader()
                        write.writerows(data)
                        print('interest is added ')
        except ValueError as e:
            print("Data/Date format error in CSV:", e)
        except OSError as e:
            print("File error:", e)

def main():
    while True:
        print('========== BANK MANAGEMENT SYSTEM ==========')
        print('1. Create Account')
        print('2. Deposit Money')
        print('3. Withdraw Money')
        print('4. Check Account Balance')
        print('5. Display Account Details')
        print('6. Transfer Money')
        print('7. Remove the account')
        print('8. Add Interest to Savings Account')
        print('9. Display All Accounts')
        print('10. Exit')
        print('============================================')
        try:
            choice=int(input('Enter your choice:'))
            if choice==10:
                break
            elif choice==1:                    
                name=input('enter your name:')
                age=int(input('enter your age:'))
                print('which type fo account do you want:\n 1.for saings account \n 2. current account')
                type=int(input('enter your choice:'))
                if type ==1:
                    account_type='savings'
                elif type ==2:
                    account_type='current'
                else:
                    print('invalid choice')
                balance=int(input('enter how much amount you want to enter:'))
                try:
                    a=add_account(name,age,balance,account_type)
                    a.display()
                except ValueError as e:
                        print('error:',e)
            elif choice==2:           
                acc_id=int(input('enter account id:'))
                edit_account.deposit(acc_id)
            elif choice==3:
                acc_id=int(input('enter account id:'))
                edit_account.withdraw(acc_id)
            elif choice==4:
                acc_id=int(input('enter account id:'))
                view_account.acc_balance(acc_id)
            elif choice==5:
                acc_id=int(input('enter account id:'))
                view_account.display_acc(acc_id)
            elif choice==6:
                acc_id=int(input('enter account id:'))
                edit_account.trans_acc(acc_id)
            elif choice==7:
                acc_id=int(input('enter account id:'))
                edit_account.del_account(acc_id)
            elif choice==8:
                saving.interest()
            elif choice==9:
                view_account.see_all_account()
        except ValueError as e:
            print("Invalid input error:", e)
        except Exception as e:
            print("Unexpected error:", e)

    
main()