# -----------------------------
# CONTROLLER (Finds & Controls Smart Light)
# -----------------------------
from zeroconf import Zeroconf, ServiceBrowser
import requests, time, socket, random

class Listener:
    def __init__(self):
        self.services = {}

    def add_service(self, zeroconf, service_type, name):
        info = zeroconf.get_service_info(service_type, name)
        if info:
            address = socket.inet_ntoa(info.addresses[0])
            port = info.port
            self.services[name] = (address, port)
            print(f"[+] Found device: {name} at {address}:{port}")

    def update_service(self, zeroconf, type, name):
        pass

    def remove_service(self, zeroconf, type, name):
        if name in self.services:
            del self.services[name]
            print(f"[-] Device removed: {name}")


def send_command(address, port, path, data=None):
    url = f"http://{address}:{port}{path}"
    try:
        resp = requests.post(url, json=data)
        print(f"[->] {path} | Response: {resp.json()}")
    except Exception as e:
        print(f"[!] Error sending command: {e}")


# -----------------------------
# Start Zeroconf Discovery
# -----------------------------
zeroconf = Zeroconf()
listener = Listener()

print("[i] Searching for SmartLight devices...")
ServiceBrowser(zeroconf, "_http._tcp.local.", listener)

time.sleep(5)

if not listener.services:
    print("[!] No SmartLight devices found.")
    zeroconf.close()
    exit()

# Control first device found
name, (addr, port) = next(iter(listener.services.items()))
print(f"[OK] Connected to SmartLight → {addr}:{port}")


# -----------------------------
# NEW FEATURE 1: Normal Commands
# -----------------------------
print("\n[1] Toggling Light...")
send_command(addr, port, "/toggle")
time.sleep(1)

print("[2] Turning OFF...")
send_command(addr, port, "/set", {"power": "off"})
time.sleep(1)


# -----------------------------
# NEW FEATURE 2: Automatic RANDOM Toggle Mode
# -----------------------------
print("\n[3] Starting AUTO LIGHT MODE (5 random toggles)\n")

for i in range(5):
    # Pick a random action
    action = random.choice(["on", "off"])
    print(f" -> Auto toggle {i+1}: turning {action.upper()}")
    send_command(addr, port, "/set", {"power": action})

    time.sleep(random.uniform(1, 3))  # random delay


print("\n[✔] Auto mode completed.")
zeroconf.close()
