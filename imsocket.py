import socket
def get_ip_address(domain_name):
    try:
        ip_address = socket.gethostbyname(domain_name)
        return ip_address
    except:
        return "unable to get IP address"
domain_name= input("enter domain name:")
ip_address= get_ip_address(domain_name)
print(f"the IP address of(domain name) is (ip_address)")