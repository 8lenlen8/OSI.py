import socket

# menu osi
def couche1():
    print ("Coming soon.")

def couche2():
    print ("Coming soon.")

def couche3():
    print ("Coming soon.")
    
def couche4():
    # menu de la couche 4
    choix_l4 = -1
    
    while (choix_l4 != 0):
        print ("1| Test a port")
        print ("2| Test a range of ports")
        print ("0| Main menu")
        
        choix_l4 = int(input("Selected number : "))
        
        if choix_l4 == 1:
            test_port()
        
        elif choix_l4 == 2:
            test_plage()
            
        elif choix_l4 == 0:
            print ("Main menu")
        
        else:
            print ("Invalid selection.")

def test_port():
    #demande l'ip et le port à l'utilisateur
    ip = input("Enter IP target : ")
    port = int(input("Enter port number : "))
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

def test_plage():
    #demande l'ip et les ports à l'utilisateur
    ip = input("Enter IP Target : ")
    start_port = int(input("Enter the starting port : "))
    end_port = int(input("Enter the end port : "))

    for port in range(start_port, end_port + 1):
        # defini socket1 en tant que outil de prise de réseau
        socket1 = socket.socket()
        # defini un délai de 1s sur socket1
        socket1.settimeout(1)
        # connect_ex demande à la prise de se connecter et renvoie une réponse, 0 = réussi
        result = socket1.connect_ex((ip,port))
        # ferme la connection
        socket1.close()
        # affichage
        if (result == 0):
            print (f"Port {port} is open")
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
