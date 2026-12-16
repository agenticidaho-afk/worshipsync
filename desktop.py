"""Optional local-only microphone transcription for WorshipSync."""
import argparse
import hmac
import secrets
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1:8765"
ORIGIN = "http://" + HOST
KEY = secrets.token_hex(32)
LOCK = threading.Lock()


class Desk(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(6)

    def reply(self, code, data=b"", media="text/plain"):
        self.send_response(code)
        self.send_header("Content-Type", media + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get("Host") != HOST or self.path != "/":
            return self.reply(404)
        self.reply(200, Path(__file__).with_name("WorshipSync.html").read_bytes(), "text/html")

    def do_POST(self):
        if (self.path != "/listen" or self.headers.get("Host") != HOST
                or self.headers.get("Origin") != ORIGIN
                or self.headers.get("Content-Type") != "application/octet-stream"
                or not hmac.compare_digest(self.headers.get("X-Session", "").encode(), KEY.encode())):
            return self.reply(403)
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self.reply(400)
        if not 65536 <= size <= 196608 or size % 4:
            return self.reply(400)
        if not LOCK.acquire(False):
            return self.reply(409)
        try:
            data = self.rfile.read(size)
            if len(data) != size:
                return self.reply(400)
            output = self.server.recognize(data)
            self.reply(200, output.encode())
        except Exception:
            self.reply(500)
        finally:
            LOCK.release()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", type=Path, help="Local faster-whisper model folder")
    args = parser.parse_args()
    if not args.model.is_dir():
        parser.error("Provide an existing local model directory")
    import numpy as np
    from faster_whisper import WhisperModel
    model = WhisperModel(str(args.model.resolve()), device="cpu", compute_type="int8",
                         local_files_only=True)

    def recognize(data):
        x = np.frombuffer(data, dtype="<f4")
        if not np.isfinite(x).all() or np.abs(x).max() > 2 or np.std(x) < .003:
            return ""
        segments, _ = model.transcribe(x, language="en", beam_size=1,
                                       condition_on_previous_text=False, temperature=0)
        return " ".join(s.text for s in segments if s.no_speech_prob < .5)

    with ThreadingHTTPServer(("127.0.0.1", 8765), Desk) as server:
        server.recognize = recognize
        print("Opening local rehearsal desk. Keep this window open. Ctrl+C quits.")
        webbrowser.open(ORIGIN + "/#local-" + KEY)
        server.serve_forever()


if __name__ == "__main__":
    main()
