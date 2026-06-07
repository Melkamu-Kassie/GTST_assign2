import nmap
import sys
print("[*] Initializing Nmap PortScanner... ", end="", flush=True)

try:
    nm = nmap.PortScanner()
    print("SUCCESS")
except nmap.PortScannerError:
    print("FAILED")
    print("\n[!] Error: Nmap binary not found in your system PATH.")
    print("[-] Please run: sudo apt update && sudo apt install nmap -y")
    sys.exit(1)
except Exception as e:
    print("FAILED")
    print(f"\n[!] Unexpected initialization error: {e}")
    sys.exit(1)
print("Enter target IP address: ", end="", flush=True)
target = sys.stdin.readline().strip()

if not target:
    print("[!] Error: Target IP cannot be empty.")
    sys.exit(1)
ports = "1-65535"

print(f"\n[*] Launching scan against {target} for ALL ports (1-65535)...")
print("[*] Using flags: -sV (Version) -T4 (Aggressive Timing) --open (Only active ports)")
print("[*] This will take a few minutes. Please wait...\n", flush=True)

try:
    nm.scan(hosts=target, ports=ports, arguments="-sV -T4 --open")
except Exception as e:
    print(f"[!] An error occurred during execution: {e}")
    print("[-] Tip: Make sure you are running this script with 'sudo'.")
    sys.exit(1)
hosts_found = nm.all_hosts()

if not hosts_found:
    print("[-] Scan finished. No active hosts or open ports were detected.")
    sys.exit(0)

for host in hosts_found:
    print("=" * 60)
    print(f"Host : {host} ({nm[host].hostname()})")
    print(f"State : {nm[host].state().upper()}")
    print("=" * 60)
    
    for protocol in nm[host].all_protocols():
        print(f"\nProtocol : {protocol.upper()}")
        print("-" * 50)
        
        port_list = nm[host][protocol].keys()
        for port in sorted(port_list):
            port_info = nm[host][protocol][port]

            port_state = port_info.get('state', 'unknown')
            service_name = port_info.get('name', 'unknown')
            product = port_info.get('product', '')
            version = port_info.get('version', '')
            print(f"Port: {port:<7} State: {port_state:<10} Service: {service_name} {product} {version}".strip())
            
print("\n[*] Scan complete.")