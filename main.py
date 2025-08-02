import dbcon

def check(u,p):
    db=dbcon.crud()
    res=db.login(u,p)
    return res
    
def menu():
    c=dbcon.crud()
    print("welcome..")
    while True:
        print("1.Add values \n2.Update \n3.View all product detail \n4.list of product \n5.delete \n6.Exit")
        ch=int(input('Enter your choice: '))
        if ch == 1:
            name=input("Product name: ")
            cate=input("Category: ")
            price=int(input("Price: "))
            quan=int(input("Quantity: "))
            c.added(name,cate,price,quan)
        elif ch == 2:
            pid=int(input('product Id: '))
            price=int(input('product price: '))
            c.update(pid,price)
        elif ch == 3:
            pid=int(input("Product id: "))
            c.detail(pid)
        elif ch == 4:
            c.plist()
        elif ch == 5:
            pid=int(input("Product id: "))
            c.delete(pid)
        elif ch == 6:
            print('The End...')
            break
        else:
            print('worng value...')