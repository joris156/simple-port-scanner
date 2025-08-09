import socket
import pyfiglet
import argparse

ascii_banner = pyfiglet.figlet_format("PORT SCANNER")
#print(ascii_banner)

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)      # timeout d'1 seconde
        result = sock.connect_ex((target, port))
        sock.close()
        if result == 0:
            print(f"Port {port} is open")
    except socket.gaierror:
        print(f"Hostname could not be resolved: {target}")
    except socket.error:
        print(f"Could not connect to server {target}")
    except Exception as e:
        print(f"Unexpected error: {e}")

def parse_ports(port_range):
    ports = []
    try:
        if '-' in port_range:
            start, end = port_range.split('-')
            start = int(start)
            end = int(end)
            if start > end:
                start, end = end, start
            ports = list(range(start, end+1))
        else:
            ports = [int(port_range)]
    except ValueError:
        print("Invalid port range format. Use e.g. 20-80 or 22")
    return ports

def main():
    parser = argparse.ArgumentParser(description="Simple Python Port Scanner")
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument("-p", "--ports", default="1-1024",
                        help="Port range to scan, e.g. 20-80 or 22 (default: 1-1024)")
    args = parser.parse_args()

    ports = parse_ports(args.ports)
    if not ports:
        print("No valid ports to scan. Exiting.")
        return

    print(f"Scanning {args.target} on ports: {ports[0]} to {ports[-1]}")
    for port in ports:
        scan_port(args.target, port)

if __name__ == "__main__":
    main()

