import http.server
import socketserver
import webbrowser
import threading
import os

PORT = 8000
FILENAME = "valentines.html"

def start_server():
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"Server started at http://localhost:{PORT}")
        httpd.serve_forever()

if os.path.exists(FILENAME):
    threading.Thread(target=start_server, daemon=True).start()
    # Opens specifically to the filename to avoid the directory list screen
    webbrowser.open(f"http://localhost:{PORT}/{FILENAME}")
    input(">>> Server is LIVE. Press ENTER in PyCharm to stop.\n")
else:
    print(f"ERROR: Cannot find {FILENAME} in {os.getcwd()}")