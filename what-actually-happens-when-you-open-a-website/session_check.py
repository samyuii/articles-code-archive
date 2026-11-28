import requests, time
URL="https://localhost:8443/"
t=time.perf_counter()
for _ in range(10): requests.get(URL, verify="cert.pem")
a=time.perf_counter()-t
t=time.perf_counter()
with requests.Session() as s:
    for _ in range(10): s.get(URL, verify="cert.pem")
b=time.perf_counter()-t
print(f"10x requests.get: {a*1000:.0f} ms; 10x Session.get: {b*1000:.0f} ms")
