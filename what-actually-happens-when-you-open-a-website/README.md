# What Actually Happens When You Open a Website

Code for the article *What Actually Happens When You Open a Website*: time each step between clicking a link and seeing the page, and see which steps a second visit skips.

## Files

| File | What it is |
| --- | --- |
| `open_site.py` | The script from "Timing each step from Python". It looks up a name, opens a connection, does the TLS handshake and sends one request, printing the time of each step. Change `HOST` to a site you use. |
| `lab_server.py` | A small local HTTPS server for trying the article's commands without touching a real site. It counts new connections and can wait before answering. |
| `session_check.py` | Compares ten separate `requests.get()` calls with ten calls through one `requests.Session`, against the local server, to show connection reuse. Needs the `requests` package. |

## Running it

`open_site.py` works on its own:

```bash
python3 open_site.py
```

To use the local server instead, make a throwaway certificate in this folder, start the server on port 8443, and point the scripts at `localhost`:

```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout key.pem -out cert.pem -days 1 -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost"
python3 lab_server.py 8443 0 &        # the second number is a delay in seconds before each answer
curl --cacert cert.pem https://localhost:8443/
python3 session_check.py              # needs: pip install requests
```

## Tested with

Ubuntu 24.04.5 LTS (Linux 6.18, x86_64). The tools printed:

```console
$ python3 --version
Python 3.13.18
$ curl --version 
curl 8.5.0 (x86_64-pc-linux-gnu) libcurl/8.5.0 OpenSSL/3.0.13 zlib/1.3 brotli/1.1.0 zstd/1.5.5 libidn2/2.3.7 libpsl/0.21.2 (+libidn2/2.3.7) libssh/0.10.6/openssl/zlib nghttp2/1.59.0 librtmp/2.3 OpenLDAP/2.6.10
Release-Date: 2023-12-06, security patched: 8.5.0-2ubuntu10.16
Protocols: dict file ftp ftps gopher gophers http https imap imaps ldap ldaps mqtt pop3 pop3s rtmp rtsp scp sftp smb smbs smtp smtps telnet tftp
Features: alt-svc AsynchDNS brotli GSS-API HSTS HTTP2 HTTPS-proxy IDN IPv6 Kerberos Largefile libz NTLM PSL SPNEGO SSL threadsafe TLS-SRP UnixSockets zstd
$  head -n 1

$ openssl version
OpenSSL 3.0.13 30 Jan 2024 (Library: OpenSSL 3.0.13 30 Jan 2024)
```

