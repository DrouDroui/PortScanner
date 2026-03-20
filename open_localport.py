import socket
import threading

def tcp_server(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", port))
    s.listen(5)
    print(f"[+] Port {port} ouvert")

    while True:
        conn, addr = s.accept()   # s.accept() bloque tout si il n'est pas dans le thread
        print(f"[+] Connexion reçue de {addr}")
        conn.send(b"Port ouvert") 
        conn.close()

def openlocalport(port):
    t = threading.Thread(target=tcp_server, args=(port,))
    t.daemon = True  # thread meurt quand flask meurt
    t.start()
