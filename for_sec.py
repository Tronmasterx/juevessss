ips = ["192.168.1.1", "10.0.0.5", "203.0.113.45"]

for ip in ips:
    if ip.startswith("203"):
        print(" IP externa sospechosa:", ip)
    else: 
        print(" IP no sospechosa",ip)
