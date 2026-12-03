plan1=199
print("plan1=199")
plan2=299
print("plan2=299")
plan3=499
print("plan3=399")
choice=input("enter the choice:")
match choice:
    case-1:
        print("plan1",plan1)
    case-2:
        print("plan2",plan2)
    case-3:
        print(plan3)
if plan1:
    print("1GB per day for 28 days")
elif plan2:
    print("2GB per day for 28 days")
elif plan3:
    print("3GB per day for 56 days")
else:
    print("the plan is not acceptable")
