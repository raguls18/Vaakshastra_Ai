#!/usr/bin/env python3
import http.server, os

class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

# Use relative path so it works on Render
base_dir = os.path.dirname(os.path.abspath(__file__))
if base_dir:
    os.chdir(base_dir)

# Render provides the port in the PORT environment variable
port = int(os.environ.get('PORT', 5500))
http.server.test(HandlerClass=NoCacheHandler, port=port, bind='0.0.0.0')

