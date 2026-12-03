amount=int(input("Enter the amount:"))
withdraw=int(input())
if(withdraw>0):
    if(withdraw*100):
        print("amount eligible")
    else:
        print("amount not multiple of 100")
else:
    print("not eligible")
amount-=withdraw
print(amount)
if(amount>1000):
    print("sufficient amount",amount)

