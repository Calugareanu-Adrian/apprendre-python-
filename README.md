# apprendre-python-
mon premier programme en Python pour apprendre et comprendre comment cela marche 

def addition (x,y):
    z=x+y
    print("ton resultat est", z )

def soustraction (x,y):
    z=x-y
    print("ton resultat est", z )

def multiplication (x,y):
    z=x*y
    print("ton resultat est", z )   

def division (x,y):
    if y == 0:
        print("impossible")
        return
    z=x/y
    print("ton resultat est", z )


print("donne un nombre")
x = int(input("x = "))
print("Vous avez saisi :", x)

print("donne un autre nombre")
y = int(input("y ="))
print("le nombre est " , y)

print("choisi ton operation , addition , soustraction , division , multiplication?")
z=input("z=")

if z == "addition":
    addition(x,y)

elif z =="soustraction":
        soustraction(x,y)  

elif z =="division":
     division(x,y)

elif z =="multiplication":
     multiplication(x,y)
        
     
          






#soustraction(x,y)    
#addition(x,y)
#division(x,y)
#multiplication(x,y)
