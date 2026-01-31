s ='AICW Training for BCA'
ss=s.replace('A','@')
print(ss.split(' '))
print(s.title())
print(s.join('AICW'))
print(s.strip())
list=[True,1,3,100,'Bob','Alice']
print(list)
print(list[4:6])
list.append(3.14)
list.insert(2,'charlie')
list.extend(['david','eve'])
list.remove('eve')
print(list)
list=(True,1,3,100,'Bob','Alice')
Employee={"name":"urvi","age":19,"salary":50000,"company":"google"}
print(Employee)
print(Employee.update({"age":20}))
print(Employee)
s1={1,5,'bb'}
s2={3,5,'cc'}
s3=s1.union(s2)
print(s3)
s4=s1.intersection(s2)
s3.update((10,'dd'))
print(s3)
 
while True:
    a=int(input("enter your age"))

    if a<18:
        print("you are a child")
    elif a<60:
        print("you are minor")
    else:
        print("senior citizen")
    break

n=5
for i in range(1,n+1):
    print('*'*i)

def bargraph(n):
    for i in n:
        print('* '*i)

n=[2,4,6,8]
bargraph(n)

def bargraph(n):
    for i in n[::-1]:
        print('* '*i)

n=[2,4,6,8]
bargraph(n)



def bargraph(n):
    r=max(n)
    c=len(n)
    for i in range(1,r+1):
        for j in range(1,c+1):
            if r-n[j-1]>=i:
                print('  ',end='')
            else:
                print('* ',end='')
        print()
n=[2,4,6,8]
bargraph(n)

def bargraph(n):
    r=max(n)
    c=len(n)
    for i in range(1,r-1):
        for j in range(1,c-1):
            if r-n[j-1]<=i:
                print('  ',end='')
            else:
                print('* ',end='')
        print()
n=[2,4,6,8]
bargraph(n)







class bike:
    def __init__(self,m,y,c):
        self.model=m
        self.year=y
        self.color=c
    def speed(self):
        return "the bike is moving at 20 mph"
    def display(self):
        return f"This is a {self.year} {self.color} {self.model} bike"
bullet=bike("bullet",2020,"black")
print(bullet.speed())
print(bullet.display())



    



