a = int(input("entre le nomber A :"))
b = int(input("entre le nomber B :"))
c = int(input("entre le nomber c :"))
f = f"{a}*x**2 + {b}*x + {c}"
D = b**2+4*a*c
x0 = (-b + (D**0.5))/2*a
x1 = (-b - (D**0.5))/2*a
print(f"on a   f={a}*x**2 + {b}*x + c")
print(f"c-a-d  D= {D}")
if D > 0 :
    print("Donc   D > 0")
    print("""Alors ona deux solution : x1 et x2""")
    print(f"       x1 = {x0}")
    print(f"       x2 = {x1}")
elif D < 0 :
    print("Donc   D < 0")
    print("d'uo L'equation n'a pas de solution")
else :
    print("Donc   D = 0")
    print("Alors on a une seule solution")
    print(f"       x0={x0}")