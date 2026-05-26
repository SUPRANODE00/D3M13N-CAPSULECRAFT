#!/usr/bin/env python3
"""
DEMIEN-CAPSULECRAFT: Complete Webhook Listener
"""
import os, sys, hmac, hashlib, json, datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

WEBHOOK_SECRET = b"SUPER_SECRET_TUNNEL_PASSPHRASE_MASK"
LOG_DIR = os.path.expanduser("~/DEMIEN-CAPSULECRAFT/telemetry_logs")
EMERGENCY_PASSKEY = "SECURE_HALT_PROTOCOL_2026"

if not os.path.exists(LOG_DIR): os.makedirs(LOG_DIR)

class GitHubWebhookHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args): return
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        github_signature = self.headers.get('X-Hub-Signature-256', '')
        emergency_auth = self.headers.get('X-Emergency-Passkey', '')
        payload_body = self.rfile.read(content_length)

        if emergency_auth == EMERGENCY_PASSKEY:
            with open(os.path.expanduser("~/DEMIEN-CAPSULECRAFT/.killswitch"), "w") as f: f.write(EMERGENCY_PASSKEY)
            self.send_response(200); self.end_headers(); self.wfile.write(b"Halt engaged."); sys.exit(0)

        if not github_signature or not hmac.compare_digest(f"sha256={hmac.new(WEBHOOK_SECRET, payload_body, hashlib.sha256).hexdigest()}", github_signature):
            self.send_response(403); self.end_headers(); return

        self.send_response(200); self.end_headers()
        try:
            data = json.loads(payload_body.decode('utf-8'))
            tid = hashlib.sha256(datetime.datetime.now(datetime.timezone.utc).isoformat().encode()).hexdigest()[:12]
            with open(os.path.join(LOG_DIR, f"execution_{tid}.json"), 'w') as f: json.dump({"status":"OPERATIONAL","payload":data}, f)
            print(f"[✓ INGRESS VERIFIED] Block: {tid}")
        except Exception as e: print(f"Fault: {e}")

def run_webhook_listener():
    for port in [4567, 4568, 4569]:
        try:
            HTTPServer(('', port), GitHubWebhookHandler).serve_forever()
            return
        except OSError: continue
    sys.exit(1)

if __name__ == "__main__":
    run_webhook_listener()
