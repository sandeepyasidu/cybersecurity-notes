# Simple Port Check Example
target = "192.168.1.1"
ports = [21, 22, 80, 443]

print("Checking common ports on:", target)
for port in ports:
    print("Port:", port)
