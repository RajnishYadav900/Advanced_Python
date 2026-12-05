from creditcard import creditcard

if __name__ == '__main__':
    visaCard=creditcard("ram","NIMB","10123466",50000)
    visaCard=creditcard("hari","NIC","101543466",15000)
    
    print(f'Customer:{visaCard.get_customer()}')
    print(f"Bank:{visaCard.get_bank()}")
    print(f"Account:{visaCard.get_account()}")
    print(f"Initial Balance:{visaCard.get_balance()}")
    
    visaCard.make_payment(8000)
    print(f"Balance:{visaCard.get_balance()}")
    
    if visaCard.charge(4000):
        print("charge approved")
    else:
        print("charge denied")
    print(f"Balance:{visaCard.get_balance}")        