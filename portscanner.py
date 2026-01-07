
import socket #Pythons networking library
import sys #Gives access to command line
from datetime import datetime #Used to timestamp

def scan_port(target, port):
    #Scan a single port on the target
    try:
        #Create a socket object, a socket is like a phone line to another computer
        sock=socket.socket(socket.AF_INET, socket.SOCK_STREAM) #AF_INET is IPv4 and SOCK_STREAM is the TCP protocol
        sock.settimeout(1) #Set timeout to one second, if you don't it could hang up on one port forever

        #Try to connect
        result=sock.connect_ex((target, port))
        sock.close()

        return result==0 #Returns true if port is open
    except socket.error:
        return False

def scan_ports(target, start_port=1, end_port=1024):
    #Scan a range of ports on the target
    print(f"\nScanning {target} from port {start_port} to {end_port}")
    print(f"Started at: {datetime.now()}\n")

    open_ports = []

    for port in range(start_port, end_port+1):
        if scan_port(target, port):
            print(f"Port: {port}: OPEN")
            open_ports.append(port)

    print(f"\nScanning completed at: {datetime.now()}")
    print(f"Found {len(open_ports)} open ports.")

    return open_ports

if __name__=="__main__":
    if len(sys.argv) < 2:
        print("Usage: python portscanner.py <target> [start_port] [end_port]")
        sys.exit(1)

    target = sys.argv[1]
    start_port = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end_port = int(sys.argv[3]) if len(sys.argv) > 3 else 1024

    scan_ports(target, start_port, end_port)