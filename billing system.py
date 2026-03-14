print("Welcome to store billing system")
total=0
def BillBox(total):
    product={"product1":1000,"product2":2000,"product3":5000,"product4":500,"product5":2500}
    print("Select the product from following list: ")
    print("1. product1")
    print("2. product2")
    print("3. product3")
    print("4. product4")
    print("5. product5")
    a=int(input("Choose the product from the product list: "))
    b=int(input("Enter the number of product: "))
    p=[]
    if a==1:
        total=b*product["product1"]
        for i in range(1,6):
            ab=input("User needs multi product enter eyes or no: ")
            if ab=="Yes":
                a=int(input("choose the product from product list[0 to 4]: "))
                for i in product.values():
                    p.append(i)
                total+=(b*p[a])
            else:
                break
    else:
        print("Choose the product number!! ")
        BillBox(total)
        return total
amount=BillBox(total)
charge=100
GST=(18/100)*amount
total_amount=amount+charge+GST
print("\n")
print("|_______________WELCOME TO OUR STORE______________|")
print("|_______________YOUR PRODUCT BILL_________________|")
print("|Service charge:     ",charge)
print("|Product total bill amount:    ",amount)
print("|Print 18% GST in the Amount:   ",GST)
print("|Total bill amount:  ",total_amount)
print("________________THANK YOU____________________________")
print("\n")