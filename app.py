#!/usr/bin/env python3
"""Free Private AI local web UI and Ollama proxy. Python standard library only."""
from __future__ import annotations
import json
import os
import socket
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
OLLAMA = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/")
HOST = os.environ.get("HOST", "0.0.0.0" if os.environ.get("PHONE_MODE") == "1" else "127.0.0.1")
PORT = int(os.environ.get("PORT", "8080"))

class Handler(BaseHTTPRequestHandler):
    server_version = "FreePrivateAI/1.0"
    def log_message(self, fmt, *args):
        # Avoid logging request bodies or prompts.
        print("%s - %s" % (self.address_string(), fmt % args))

    def _send(self, status, body, content_type="application/json; charset=utf-8"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _json(self, status, obj):
        self._send(status, json.dumps(obj), "application/json; charset=utf-8")

    def _ollama(self, path, payload=None, timeout=600):
        data = None if payload is None else json.dumps(payload).encode()
        req = urllib.request.Request(OLLAMA + path, data=data, headers={"Content-Type":"application/json"})
        return urllib.request.urlopen(req, timeout=timeout)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            return self._send(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
        if path == "/app.css":
            return self._send(200, (WEB / "app.css").read_bytes(), "text/css; charset=utf-8")
        if path == "/app.js":
            return self._send(200, (WEB / "app.js").read_bytes(), "text/javascript; charset=utf-8")
        if path == "/health":
            return self._json(200, {"ok": True, "ollama": OLLAMA})
        if path == "/api/tags":
            try:
                with self._ollama("/api/tags", timeout=10) as r:
                    return self._send(200, r.read())
            except Exception as e:
                return self._json(503, {"error": "Cannot reach Ollama. Start Ollama and try again.", "detail": str(e)})
        return self._json(404, {"error":"Not found"})

    def do_POST(self):
        path = urlparse(self.path).path
        if path not in ("/api/chat", "/v1/chat/completions"):
            return self._json(404, {"error":"Not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 2_000_000:
                return self._json(413, {"error":"Request body missing or too large"})
            body = json.loads(self.rfile.read(length))
            model = body.get("model") or body.get("ollama_model")
            messages = body.get("messages", [])
            if not model or not isinstance(messages, list) or not messages:
                return self._json(400, {"error":"A model and non-empty messages array are required"})
            payload = {"model": model, "messages": messages, "stream": True}
            if isinstance(body.get("options"), dict):
                payload["options"] = body["options"]
            if body.get("stream") is False and path == "/v1/chat/completions":
                payload["stream"] = False
            with self._ollama("/api/chat", payload) as upstream:
                if payload["stream"]:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/event-stream; charset=utf-8" if path == "/v1/chat/completions" else "application/x-ndjson")
                    self.send_header("Cache-Control", "no-cache")
                    self.send_header("X-Content-Type-Options", "nosniff")
                    self.end_headers()
                    for line in upstream:
                        if path == "/v1/chat/completions":
                            item = json.loads(line)
                            chunk = {"id":"chatcmpl-local","object":"chat.completion.chunk","choices":[{"index":0,"delta":{"content":item.get("message",{}).get("content","")},"finish_reason":"stop" if item.get("done") else None}]}
                            self.wfile.write(("data: "+json.dumps(chunk)+"\n\n").encode())
                            if item.get("done"):
                                self.wfile.write(b"data: [DONE]\n\n")
                        else:
                            self.wfile.write(line)
                        self.wfile.flush()
                else:
                    result = json.loads(upstream.read())
                    answer = result.get("message", {}).get("content", "")
                    return self._json(200, {"id":"chatcmpl-local","object":"chat.completion","choices":[{"index":0,"message":{"role":"assistant","content":answer},"finish_reason":"stop"}]})
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            return self._json(e.code, {"error":"Ollama request failed", "detail":detail[:2000]})
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            return self._json(503, {"error":"Cannot reach Ollama. Make sure Ollama is running.", "detail":str(e)})
        except (ValueError, KeyError, TypeError) as e:
            return self._json(400, {"error":"Invalid request", "detail":str(e)})
        except BrokenPipeError:
            return

def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 80))
        return s.getsockname()[0]
    except OSError:
        return "your-computer-ip"
    finally:
        s.close()

if __name__ == "__main__":
    phone = os.environ.get("PHONE_MODE") == "1"
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print("\n🔒 Free Private AI is ready")
    print(f"   This PC: http://127.0.0.1:{PORT}")
    if phone:
        print(f"   Phone:   http://{lan_ip()}:{PORT}  (trusted Wi-Fi only)")
    print("   Stop with Ctrl+C\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Free Private AI...")
        server.server_close()
