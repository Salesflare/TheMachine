"""Search by meaning for the evals: the release's own small program and model (machine/app/search_files.py), behind a local address, as evals/fence.py lets an eval start no program.

    python3 evals/pages/meaning.py <port> <data folder>      # fetches both once, then serves /v1/embeddings"""
import http.server
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent)]


def block(url):
    """The `embeddings` block of the config for that address."""
    from machine.search import local
    return dict(enabled=True, url=url, model=local.pin()[0]['model']['name'], dims=local.DIMS, closeness_ranking=True)


def serve(port, folder):
    from machine.app import search_files
    from machine.search import embeddings, local
    config = dict(database=str(Path(folder) / 'world.sqlite'), meaning_search=True)
    if not search_files.ready(config):
        sys.exit('no search program for this computer')
    found = local.settings(config)

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, data):
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())

        def do_GET(self):
            self.reply(dict(data=[dict(id=found['model'])]))

        def do_POST(self):
            texts = json.loads(self.rfile.read(int(self.headers['Content-Length'])))['input']
            self.reply(dict(data=[dict(index=n, embedding=v) for n, v in enumerate(embeddings.request(found, texts))]))
    http.server.ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()


if __name__ == '__main__':
    serve(int(sys.argv[1]), sys.argv[2])
