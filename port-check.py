# Common network ports and what they usually do
services = {
    21: "FTP (File Transfer)",
    22: "SSH (Secure Remote Login)",
    80: "HTTP (Web Traffic)",
    443: "HTTPS (Secure Web Traffic)"
}

for port, service in services.items():
    print("Port", port, "->", service)
