# menu osi
def couche1():
    print ("Coming soon.")

def couche2():
    print ("Coming soon.")

def couche3():
    print ("Coming soon.")

def couche4():
    print ("Coming soon.")

def couche5():
    print ("Coming soon.")

def couche6():
    print ("Coming soon.")

def couche7():
    print ("Coming soon.")

# variable choix
choix = -1
# menu
while (choix !=  0):
    print ("1 --- Physical.")
    print ("2 --- Data Link.")
    print ("3 --- Network.")
    print ("4 --- Transport.")
    print ("5 --- Session.")
    print ("6 --- Presentation.")
    print ("7 --- Application.")
    print ("0 --- Leave.")

    choix = int(input("- NUMBER :"))

    if choix == 1:
        couche1()
    
    elif choix == 2:
        couche2()
    
    elif choix == 3:
        couche3()
    
    elif choix == 4:
        couche4()
    
    elif choix == 5:
        couche5()
    
    elif choix == 6:
        couche6()
    
    elif choix == 7:
        couche7()
    
    elif choix == 0:
        print ("Bye.")
    
    else:
        print ("Invalid selection.")
