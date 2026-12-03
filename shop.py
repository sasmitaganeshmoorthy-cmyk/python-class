amount=int(input())
if amount>=10000:
    discount=20
    print(discount)
elif 5000<amount<10000:
    discount=10
    print(discount)
elif 2000<amount<5000:
    discount=5
    print(discount)
else:
    print("no discount")
disc=amount*(discount/100)
print(disc)
final_bill=amount-disc
print(final_bill)


  

    
