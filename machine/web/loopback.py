"""The web servers The Machine starts on 127.0.0.1 (the dashboard, App.serve; the key-waiting page, waiting.py).

http.server's own server names itself when it binds, with socket.getfqdn on its address: a reverse DNS lookup that
can take seconds on macOS before the server answers anything. Nothing here reads that name, so Server binds without
the lookup."""
import http.server
import socketserver

from machine import busy_threads


class Server(http.server.ThreadingHTTPServer):
    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = 'localhost', self.server_address[1]  # what HTTPServer sets, without the lookup

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            busy_threads.gone('requests')
