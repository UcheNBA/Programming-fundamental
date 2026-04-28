def check_loan_eligibility(age, income, credit_score, has_criminal_record):
    if age < 18:
        print("Your loan is rejected")
    
    elif income < 50000:
        print("Your loan is rejected")

    elif credit_score < 600:
        print("Your loan is rejected")

    elif has_criminal_record == True:
        print("Your loan is rejected")

    else:
        print("Your loan is Approved") 


check_loan_eligibility(18, 50000, 600, False)
check_loan_eligibility(18, 40000, 500, False)
check_loan_eligibility(1, 5000, 60, True)
