# Simple TCP Network Scanner

    # This program tests for open TCP ports within a single host (scanme.nmap.org used for testing) and returning open or closed 
    #
    # WARNING: There still might be multiple bugs within this program. 
    #
    # HOW TO USE: Ensure that you are in the correct directory with scanner. 
    # To scan for open ports, simply enter python3 network_scan.py <hostname> <ports> 
    #
    # Version 1.0 
    #
    # Created by: Simon Kuester

#

import sys # Module to access command line arguments (needed for actually executing the program in the terminal)
import socket # Module that is used for testing and creating network connections (ONLY TCP)

# A limited dictionary that helps to identify common port services that might be open
PORT_SERVICES = {

    20: "FTP (File Transfer Protocol)",
    21: "FTP (File Transfer Protocol)",
    22: "SSH (Secure Shell)",
    23: "Telnet",
    25: "SMTP (Simple Mail Transfer Protocol)",
    80: "HTTP (Hypertext Transfer Protocol)",
    443: "HTTPS (HTTP Secure)",
    3389: "RDP (Remote Desktop Protocol)"
}

args = sys.argv[1:] # sys.argv[0] holds the program name (network_scan) so we need to slice it so we can read the actual arguments

# This function takes the hostname and desired ports to scan (as stated within the competition info)
def check_port(hostname, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #Referred to the python documentation on sockets to create this object 
    try:
        result = sock.connect_ex((hostname, port)) #sock.connect attempts to connect to the hostname 
        sock.close()
    except socket.error as e: #If there is something wrong with the connection, an error is thrown 
        print("ERROR: " + str(e))
        return "ERROR"

    return result


    
hostname = args[0] 
ports = args[1:] # Expecting the user to seperate each port with a space rather than commas. 

print(f'{"PORT":<6}{"STATE":<6}{"  SERVICE":<6}') #Formatting to look similar to standard nmap 

for port in ports: #For loop to go through each port and check if they are open or not.
    port = int(port)
    result = check_port(hostname, port)
    service = PORT_SERVICES.get(port, "Unknown") # Prints unknown to all services not within the established dictionary 

    if result == 0:  # 0 means that there was an open connection
            print(f'{port:<6}{"open":<8}{service:<6}')
    elif result != 0 and result != "ERROR": # If there wasn't an error or an open connection, prints closed
            print(f'{port:<6}{"closed":<8}{service:<40}')
    elif result == "ERROR": # Used in case of user input error
            print("An error has occured, please try again")
            





    