from pymysql import*
class crud:
    def __init__(self):
        self.con=connect(host='localhost',user='root',password='python',db='demo') 
    
    def login(self,u,p):
        q="select *from login where user='{0}' and password='{1}'".format(u,p)
        cur=self.con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        k=0
        for i in res:
            for j in i:
                k=k+1
        if k==0:
            return False
        else:
            return True
    def added(self,name,cate,price,quan):
        q="insert into ism (pname,category,price,quantity) values('{0}','{1}',{2},{3})".format(name,cate,price,quan)
        cur=self.con.cursor()
        res=cur.execute(q)
        self.con.commit()
        print('successfully value added' if res!=0 else "failed")
        cur.close()
        print()
    def update(self,pid,price):
        q="update ism set price={0} where pid={1}".format(price,pid)
        cur=self.con.cursor()
        res=cur.execute(q)
        self.con.commit()
        print('successfully value added' if res!=0 else "failed")
        cur.close()
        print()
    def detail(self,pid):
        q="select *from ism where pid={0}".format(pid)
        cur=self.con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        for i in res:
            for j in i:
                print(j,end="|")
            print()
        cur.close()
        print()
    def plist(self):
        q="select *from ism"
        cur=self.con.cursor()
        cur.execute(q)
        res=cur.fetchall()
        for i in res:
            for j in i:
                print(j,end="|")
            print()
        cur.close()
        print()
    def delete(self,pid):
        q="delete from ism where pid='{0}'".format(pid)
        cur=self.con.cursor()
        res=cur.execute(q)
        self.con.commit()
        cur.close()
        print("Delete" if res!=0 else 'failed')
        print()