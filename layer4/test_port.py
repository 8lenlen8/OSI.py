import socket

# menu osi
def couche1():
    print ("Coming soon.")

def couche2():
    print ("Coming soon.")

def couche3():
    print ("Coming soon.")

def couche4():
    #demande l'ip et le port à l'utilisateur
    ip = input("Enter IP Target : ")
    port = int(input("Enter Port Number : "))
    # defini socket1 en tant que outil de prise de réseau
    socket1 = socket.socket()
    # defini un délai de 2s sur socket1
    socket1.settimeout(2)
    # connect_ex demande à la prise de se connecter et renvoie une réponse, 0 = réussi
    result = socket1.connect_ex((ip, port))
    # ferme la connection
    socket1.close()

    # résultat
    if result == 0:
        print (f"Port {port} is open")

    else:
        print (f"Port {port} is closed")

def couche5():
    print ("Coming soon.")

def couche6():
    print ("Coming soon.")

def couche7():
    print ("Coming soon.")

# variable choix
choix = -1
# menu
print ("'-___OSI.PY___-'")

while (choix !=  0):
    print ("LAYER 1 -- Physical --")
    print ("LAYER 2 -- Data Link --")
    print ("LAYER 3 -- Network --")
    print ("LAYER 4 -- Transport --")
    print ("LAYER 5 -- Session --")
    print ("LAYER 6 -- Presentation ---")
    print ("LAYER 7 -- Application ---")
    print ("LAYER 0 -- Leave ---")

    choix = int(input("- Layer Number : "))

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
