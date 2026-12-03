# SERVER

import socket

# 1. Creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Binding -> associare la socket all'IP e alla porta
local_host = "127.0.0.1"
local_port = 8000
s.bind((local_host, local_port))
print(f'Socket creata e associata a {local_host}:{local_port}')

# 3. Ascolto (listen)
s.listen(10)
print('Socket in ascolto')

# 4. Accettare la connessione
print('Attesa ...')
conn, addr = s.accept()
ip_remote = addr[0]
port_remote =  str(addr[1])
print(f'Connessione da {ip_remote}:{port_remote}')

# 5. Ricezione del messaggio
while True:
    msg = conn.recv(4096).strip()
    # in caso di connessione chiusa msg = b"", una stringa vuota
    msg = msg.decode()  # da bytes a stringa
    if msg == 'exit':
        break
    print (msg)

# 6. Risposta
    risposta=input('>> ').strip()
    conn.sendall(risposta.encode())

# 7. Chiusura delle socket
conn.close()
s.close()