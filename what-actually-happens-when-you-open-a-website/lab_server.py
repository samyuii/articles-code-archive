import http.server, ssl, sys, time
conns = 0  # counts new TCP connections
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def setup(self):
        global conns; conns += 1
        print("new connection", conns, flush=True)
        super().setup()
    def do_GET(self):
        time.sleep(float(sys.argv[2]) if len(sys.argv) > 2 else 0)
        body = b"<!doctype html><title>lab</title><p>hello</p>\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); ctx.load_cert_chain("cert.pem", "key.pem")
srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
srv.serve_forever()
