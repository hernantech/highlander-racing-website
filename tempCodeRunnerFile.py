# Simple HTTP server for local development
# This script serves the current directory on http://localhost:8000

import http.server
import socketserver

# Define the port to serve on
PORT = 8000

# Handler for serving files from the current directory
Handler = http.server.SimpleHTTPRequestHandler

# Create the server
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving at http://localhost:{PORT}")
    try:
        # Start the server
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down the server.")
        httpd.server_close()
