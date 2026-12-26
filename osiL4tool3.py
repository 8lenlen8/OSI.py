import socket
import psutil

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
        print("\033[34m")
        print ("1| Test a port")
        print ("2| Test a range of ports")
        print ("3| Ports Listening")
        print ("0| Main menu")
        print("\033[0m")
        
        choix_l4 = int(input("\033[35m- Selected number : \033[0m"))
        
        if choix_l4 == 1:
            test_port()
        
        elif choix_l4 == 2:
            test_plage()
            
        elif choix_l4 == 3:
            ports_ecoute()
        
        elif choix_l4 == 0:
            print ("Main menu")
        
        else:
            print ("Invalid selection.")

def test_port():
    #demande l'ip et le port à l'utilisateur
    ip = input("\033[35mEnter IP Target : \033[0m")
    port = int(input("\033[35mEnter port number : \033[0m"))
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
        print (f"\033[32mPort {port} is open\033[0m")

    else:
        print (f"\033[31mPort {port} is closed\033[0m")

def test_plage():
    #demande l'ip et les ports à l'utilisateur
    ip = input("\033[35mEnter IP Target : \033[0m")
    start_port = int(input("\033[35mEnter the starting port : \033[0m"))
    end_port = int(input("\033[35mEnter the end port : \033[0m"))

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
            print (f"\033[32mPort {port} is open\033[0m")
            
def ports_ecoute():
    # defini tcp, recupere les connections tcp
    tcp = psutil.net_connections(kind="tcp")
    port = []
    # boucle for pour afficher les ports en ecoute
    for connexion in tcp:
        if connexion.status == "LISTEN":
            clp = connexion.laddr.port
            if clp not in port:
                port.append(clp)

    print ("\033[34m|__________________________|\033[0m")
    print (f"   State    \033[34m|\033[0m    Port")
    print ("\033[34m|___________|______________|\033[0m")
    for line in sorted(port):
        print(f"   \033[32mLISTEN\033[0m    \033[34m|\033[0m    \033[33m{line}\033[0m")
    
def couche5():
    print ("Coming soon.")

def couche6():
    print ("Coming soon.")

def couche7():
    print ("Coming soon.")

# variable choix
choix = -1
# menu
print ("=========================")
print ("       MENU OSI.PY")
print ("=========================")

while (choix !=  0):
    print("\033[34m")
    print ("LAYER 1 -- Physical")
    print ("LAYER 2 -- Data Link")
    print ("LAYER 3 -- Network")
    print ("LAYER 4 -- Transport")
    print ("LAYER 5 -- Session")
    print ("LAYER 6 -- Presentation")
    print ("LAYER 7 -- Application")
    print ("LAYER 0 -- Leave")
    print("\033[0m")

    choix = int(input("\033[35m- Layer Number : \033[0m"))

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
