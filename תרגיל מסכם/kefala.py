def kefala(x, y):
    if x % y == 0 or y % x == 0:
        return True
    return False

while True:
    a = int(input("מספר 1: "))
    if a < 0:
        break
    
    b = int(input("מספר 2: "))
    if b < 0:
        break
    
    if kefala(a, b):
        print(" אחד הוא מכפלה של השני")
    else:
        print(" אף אחד לא מכפלה של השני")
    
    print()  

print("סיום")
