Q=int(input("enter the quentity:"))
P=int(input("enter the price:"))
total_price=Q*P
discount=(total_price*10/100)
final_price=total_price-discount
print("total_price:",total_price)
print("discount:",discount)
print("final_price:",final_price)