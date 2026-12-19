pwd = [x.strip() for x in open("pass.txt") if x.strip()]

p=[]
for i,pw in enumerate(pwd) : 
    if i % 3 ==0 :
        print("wiener")        
    else : 
        print("carlos")
