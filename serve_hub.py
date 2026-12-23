import functools, http.server, os, socketserver, webbrowser
PORT = 8080
ROOT = os.path.dirname(os.path.abspath(__file__))
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
    url = f"http://127.0.0.1:{PORT}/"
    print("Serving My Hub at", url)
    webbrowser.open(url)
    httpd.serve_forever()
