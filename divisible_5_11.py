num=int(input("enter the number"))
if( 5%num==0 and 11%0==0 ):
 print("yes it is divisible")
elif(num%5==0):
  print("its only 5 divisible")
elif(num%11==0):
  print("its only 11 divisible")
else:
  print("no its not divisible")