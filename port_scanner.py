import socket
import time
from concurrent.futures import ThreadPoolExecutor

def scan(ip, start_port, end_port):
    start = time.time()
    portsouverts = []

    if end_port - start_port > 3000:
        raise ValueError("Plage trop grande")

    def scan_port(port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        if s.connect_ex((ip, port)) == 0:
            print(f"Port {port} ouvert")
            portsouverts.append(port)

        s.close()

    with ThreadPoolExecutor(max_workers=200) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, port)

    print(f"Scan terminé en {time.time()-start}s")
    return portsouverts
