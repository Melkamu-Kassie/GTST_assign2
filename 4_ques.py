import socket
import struct
import os
import sys
from threading import Thread
import subprocess

def get_gateway_ip():
    """Extracts the default gateway IP from the system routing table."""
    try:
        
        with open("/proc/net/route") as fh:
            for line in fh:
                fields = line.strip().split()
                if fields[1] == '00000000':  
                    return socket.inet_ntoa(struct.pack("<L", int(fields[2], 16)))
    except Exception:
        try:
            import netifaces
            gws = netifaces.gateways()
            return gws['default'][socket.AF_INET][0]
        except (ImportError, KeyError):
            return "Unknown (Could not parse routing table)"

def determine_ip_class(ip_address):
    """Determines the class (A, B, C, D, E) of a given IP address."""
    try:
        first_octet = int(ip_address.split('.')[0])
        if 1 <= first_octet <= 126:
            return "Class A (Large Network)"
        elif 128 <= first_octet <= 191:
            return "Class B (Medium Network)"
        elif 192 <= first_octet <= 223:
            return "Class C (Small/Local Network)"
        elif 224 <= first_octet <= 239:
            return "Class D (Multicast)"
        elif 240 <= first_octet <= 254:
            return "Class E (Experimental/Research)"
        else:
            return "Loopback or Special Address"
    except (ValueError, IndexError):
        return "Invalid IP"

def ping_host(ip, active_hosts):
    """Pings a single IP address to check if it's active."""
    with open(os.devnull, 'w') as devnull:
        res = subprocess.call(["ping", "-c", "1", "-W", "1", ip], stdout=devnull, stderr=devnull)
        if res == 0:
            active_hosts.append(ip)

def discover_hosts(gateway_ip):
    """Scans the local /24 subnet based on the gateway IP."""
    if "Unknown" in gateway_ip or "Invalid" in gateway_ip:
        print("[!] Cannot discover hosts without a valid gateway IP.")
        return

    print(f"[*] Scanning subnet based on gateway: {gateway_ip}...")
    ip_parts = gateway_ip.split('.')
    base_subnet = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}."
    
    active_hosts = []
    threads = []
    for i in range(1, 255):
        target_ip = base_subnet + str(i)
        t = Thread(target=ping_host, args=(target_ip, active_hosts))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

    print(f"\n[+] Discovery Scan Results:")
    print("-" * 40)
    for host in sorted(active_hosts, key=lambda x: int(x.split('.')[-1])):
        role = " (Gateway)" if host == gateway_ip else ""
        print(f"  -> Host Online: {host}{role}")
    print("-" * 40)
    print(f"[[*] Total active hosts found: {len(active_hosts)}")

if __name__ == "__main__":
    print("=" * 50)
    print("         HOST DISCOVERY & NETWORK TOOLS         ")
    print("=" * 50)
    gateway = get_gateway_ip()
    print(f"[+] Default Gateway IP : {gateway}")

    ip_class = determine_ip_class(gateway)
    print(f"[+] IP Address Class   : {ip_class}")
    print("=" * 50)

    discover_hosts(gateway)