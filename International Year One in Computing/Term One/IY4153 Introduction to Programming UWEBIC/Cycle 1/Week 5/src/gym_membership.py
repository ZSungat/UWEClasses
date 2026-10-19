def show_welcome():
    print("Welcome to FitLife Gym")
def calculate_monthly_fee(plan):
    if (plan == "basic"):
        return 20
    else:
        return 35
        

def show_member_summary(name, plan, fee):
    print(name)
    print(plan)
    print(fee)

show_welcome()
calculate_monthly_fee("premium")
show_member_summary("Sungat","premium","premium")   