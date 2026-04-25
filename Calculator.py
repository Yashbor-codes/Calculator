ans=0
k=input("Choose one:\n + \n - \n * \n / \n ")
while k == "+":
    f=float(input("Enter a number: "))
    k=input("Choose one:\n + \n - \n * \n / \n =\n ")
    ans+=f
while k == "-":
    f=float(input("Enter a number: "))
    k=input("Choose one:\n + \n - \n * \n /  \n =\n")
    ans-=f
while k == "*":
    f=float(input("Enter a number: "))
    k=input("Choose one:\n + \n - \n * \n / \n=\n")
    ans*=f
while k == "/":
    f=float(input("Enter a number: "))
    k=input("Choose one:\n + \n - \n * \n / \n = \n")
    ans=ans/f
while k=="=":
    print(ans)
    break

    
