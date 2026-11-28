import socket, ssl, time

HOST = "example.com"   # change this to a site you use
start = time.perf_counter()
def now(): return f"{(time.perf_counter() - start) * 1000:6.1f} ms"

ip = socket.gethostbyname(HOST)                      # DNS lookup
print(now(), "DNS answer:", ip)
sock = socket.create_connection((ip, 443))           # TCP handshake
print(now(), "connection open")
ctx = ssl.create_default_context()
tls = ctx.wrap_socket(sock, server_hostname=HOST)    # TLS handshake
print(now(), "connection is private")
tls.sendall(f"GET / HTTP/1.1\r\nHost: {HOST}\r\nConnection: close\r\n\r\n".encode())
first = tls.recv(1)                                  # wait for the answer
print(now(), "first byte of the answer")
print((first + tls.recv(100)).split(b"\r\n")[0].decode())
tls.close()
