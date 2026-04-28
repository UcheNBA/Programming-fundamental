Account_balance = 10000
withdrawal_amount = float(input("Enter amount to withdraw: "))

if withdrawal_amount <= Account_balance:
    print("Payment successful.");

elif withdrawal_amount >= Account_balance:
    print("Insufficient funds.");

elif withdrawal_amount <= 0:
    print("Invalid amount balance.");
else:    
    print("Temporary not available.");                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   