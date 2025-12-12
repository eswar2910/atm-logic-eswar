UserName = input("enter your usesrname :")
pin = int(input("enter your pin:"))
balance = 1000
print("welcome to banking...")
if( UserName == "kd prasad" and pin == 123456 ):
    while True:
        list=["1.Deposite","2.withdral","3.Balance Enquire","4.tranfer money","5.exit"]
        for i in list:
            print(i)
        option = int(input("select your service :"))
        if(option == 1):
            deposite=int(input("Enter Your Amount :"))
            if( deposite %100 ==0):
                 balance= balance + deposite
                 print("{} is Deposite to your account..1 ".format(deposite))
            else:
                print("invalid deposite amount!")     
        elif(option==2):
            WAmount=int(input("enter the amount :")) 
            if( WAmount <= balance and WAmount %100==0):
                 balance= balance - WAmount
                 print("{} is Deposite to your account ".format(WAmount))
            else:
                print("insufficient fund !")     
        elif(option==3):
            print("your current balance amount is {}".format(balance))

        elif(option==4):
            recevier=input("enter recevier name:")
            num=int(input("enter recevier id :"))

            if( recevier =="eswar" and num==143143 ):
                tranfer=int(input("enter amount you want  to tranfer:$"))
                if(tranfer<= balance):
                     balance=balance-tranfer
                     print("{}$ is tranfer into to the {} ".format(tranfer,recevier))
                else:
                    print("insufficient fund!")  
            else:
                print("recevier details not found !")           
        else:
            print("thank you for banking....")
            break    








