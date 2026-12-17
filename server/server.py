import json
import os
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")

PAGE = """<!doctype html>
<html><head><meta charset="utf-8"><title>Caesar Cipher (C + ASM)</title>
<style>
body{font-family:sans-serif;max-width:480px;margin:40px auto;padding:0 16px}
input,select,button,textarea{width:100%;padding:10px;margin:6px 0 12px;box-sizing:border-box;font-size:16px}
#out{background:#f2f2f2;padding:12px;min-height:24px;word-break:break-all}
</style></head><body>
<h2>Caesar Cipher</h2>
<label>Mode</label>
<select id="mode"><option value="1">Encrypt</option><option value="2">Decrypt</option></select>
<label>Key</label><input id="key" type="number" value="3">
<label>Text</label><textarea id="text" rows="3">Hello, World!</textarea>
<button onclick="go()">Run</button>
<div id="out"></div>
<script>
async function go(){
  const r = await fetch('/run',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({mode:document.getElementById('mode').value,
      key:document.getElementById('key').value,
      text:document.getElementById('text').value})});
  const d = await r.json();
  document.getElementById('out').textContent = d.result || d.error;
}
</script></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._send(200, PAGE, "text/html; charset=utf-8")

    def do_POST(self):
        if self.path != "/run":
            self._send(404, "{}", "application/json")
            return
        length = int(self.headers.get("Content-Length", 0))
        try:
            req = json.loads(self.rfile.read(length))
            mode = int(req["mode"])
            key = int(req["key"])
            text = str(req["text"]).splitlines()[0][:255] if str(req["text"]) else ""
            if mode not in (1, 2):
                raise ValueError("bad mode")
        except Exception:
            self._send(400, json.dumps({"error": "Invalid input"}), "application/json")
            return

        exe = os.path.join(BASE, "caesar.exe" if os.name == "nt" else "caesar")
        if not os.path.exists(exe):
            msg = f"Compiled program not found: {exe}. From the project folder run: make"
            self._send(200, json.dumps({"error": msg}), "application/json")
            return

        stdin = f"{mode}\n{key}\n{text}\n"
        try:
            proc = subprocess.run([exe], input=stdin, capture_output=True,
                                  text=True, timeout=5)
        except Exception as e:
            self._send(200, json.dumps({"error": f"Could not run program: {e}"}),
                       "application/json")
            return

        label = "Encrypted: " if mode == 1 else "Decrypted: "
        if proc.returncode != 0 or label not in proc.stdout:
            msg = f"Program failed (exit code {proc.returncode}). {proc.stderr}"
            self._send(200, json.dumps({"error": msg}), "application/json")
            return
        result = proc.stdout.rsplit(label, 1)[-1].rstrip("\r\n")
        self._send(200, json.dumps({"result": result}), "application/json")


if __name__ == "__main__":
    print("Open http://localhost:8000")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
