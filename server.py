import json
import uuid
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

# Base de données simulée
documents_db = {}

# Token (simulation Auth)
VALID_TOKEN = "secret-token-abc123"


class APIHandler(BaseHTTPRequestHandler):

    # envoyer réponse JSON
    def send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    # vérifier authentification
    def check_auth(self):
        auth = self.headers.get("Authorization", "")

        if auth != f"Bearer {VALID_TOKEN}":
            self.send_json(401, {
                "error": "Unauthorized"
            })
            return False
        return True

    # GET
    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {
                "status": "ok",
                "documents": len(documents_db)
            })
        else:
            self.send_json(404, {
                "error": "Not found"
            })

    # POST
    def do_POST(self):

        # vérifier endpoint
        if self.path != "/documents":
            self.send_json(404, {"error": "Not found"})
            return

        # vérifier auth
        if not self.check_auth():
            return

        # lire body
        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length)

        # convertir JSON
        try:
            data = json.loads(raw_body)
        except:
            self.send_json(400, {"error": "Invalid JSON"})
            return

        # validation
        title = data.get("title", "")
        content = data.get("content", "")

        if not title or not content:
            self.send_json(400, {"error": "Missing fields"})
            return

        # créer document
        doc_id = str(uuid.uuid4())

        documents_db[doc_id] = {
            "id": doc_id,
            "title": title,
            "content": content,
            "created_at": datetime.utcnow().isoformat()
        }

        # réponse
        self.send_json(201, documents_db[doc_id])


# lancer serveur
if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8080), APIHandler)
    print("🚀 Serveur lancé sur http://127.0.0.1:8080")
    server.serve_forever()