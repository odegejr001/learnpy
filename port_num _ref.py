import pyfiglet
from colorama import Fore, Style, Back
kypn = pyfiglet.figlet_format("KYPN", font='big')
welcome = pyfiglet.figlet_format("Know Your Port Numbers!", font='term')
name = pyfiglet.figlet_format("Odegejr", font='pagga')
clear_color = Style.RESET_ALL
print(Fore.CYAN + kypn)
print(Fore.CYAN + welcome)
print(Fore.GREEN + name)
print(clear_color)

ports = {
    "20": "FTP File Transfer Protocol(Data Transfer)",
    "21": "FTP File Transfer Protocol(Control)",
    "22": "SSH - Secure Shell",
    "23": "Telnet Unencrypted text communications",
    "25": "SMTP Simple Mail Transfer Protocol - Email routing",
    "53": "DNS Domain Name System",
    "67": "DHCP Dynamic Host Configuration Protocol(Server)",
    "68": "DHCP Dynamic Host Configuration Protocol(Client)",
    "69": "TFTP Trivial File Transfer Protocol",
    "80": "Hypertext Transfer Protocol (HTTP) - Web traffic",
    "110": "Post Office Protocol v3 (POP3) - Email retrieval",
    "119": "Network News Transfer Protocol (NNTP)",
    "123": "Network Time Protocol (NTP)",
    "143": "Internet Message Access Protocol (IMAP) - Email retrieval",
    "161": "Simple Network Management Protocol (SNMP)",
    "162": "Simple Network Management Protocol (SNMP) Trap",
    "179": "Border Gateway Protocol (BGP)",
    "389": "Lightweight Directory Access Protocol (LDAP)",
    "443": "HTTP Secure (HTTPS) - Encrypted web traffic",
    "445": "Server Message Block (SMB) - Windows file sharing/ Active Directory",
    "465": "SMTP Secure (SMTPS)",
    "514": "SYSLOG",
    "587": "SMTP (Message Submission)",
    "636": "LDAP over SSL (LDAPS)",
    "993": "IMAPS IMAP Secure ",
    "995": "POP3 Secure (POP3S)",
    # --- Common Registered / Application Ports ---
    "1194": "OpenVPN",
    "3306": "MySQL Database / MariaDB",
    "3389": "Remote Desktop Protocol (RDP)",
    "5432": "PostgreSQL Database", 
    "6379": "REDIS In-Memory Data Store",
    "8080": "HTTP Alternate (commonly used for web proxies and caching servers)/ Tomcat",
    "8443": "HTTPS Alternate",
}

print(Fore.RED + "Press q to quit") 
print(clear_color)
repeat = True
while repeat:
    user_search = input("What port would you like to know about?\n> ")
    if user_search == "q":
        break

    for key, value in ports.items():
        if user_search.lower() in value.lower():
            print(Fore.GREEN + f"Port {key}")
            print(Fore.CYAN + value)
            print(clear_color)
        elif user_search.lower() in key:
            print(Fore.GREEN + f"{user_search} : {value}.")
            print(clear_color)
    # if user_search.lower() not in (value.lower(), key):
    #     print(Fore.RED+ "404-Uknown") 
    #     print(Style.RESET_ALL)
