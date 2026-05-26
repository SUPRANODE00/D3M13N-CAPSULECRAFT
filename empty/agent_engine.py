#!/usr/bin/env python3
"""
DEMIEN-CAPSULECRAFT: Second-Generation Webhook Listener & HMAC Validator
Natively listens for live GitHub repository events over secure tunnels.
"""

import os
import hmac
import hashlib
import json
import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

# --- SECURITY CONTEXT CONFIGURATION ---
# Define the shared secret configured in your GitHub Webhook settings
WEBHOOK_SECRET = b"SUPER_SECRET_TUNNEL_PASSPHRASE_MASK"
LOG_DIR = "./telemetry_logs"

# Ensure automated log infrastructure directories exist safely
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)


class GitHubWebhookHandler(BaseHTTPRequestHandler):

    def log_message(self, format, *args):
        """Suppresses default console logs to preserve visual terminal layout."""
        return

    def do_POST(self):
        """Processes and cryptographically verifies incoming webhook payloads."""
        # 1. Capture payload length and headers
        content_length = int(self.headers.get('Content-Length', 0))
        github_signature = self.headers.get('X-Hub-Signature-256', '')
        event_type = self.headers.get('X-GitHub-Event', 'unknown')

        # Read the raw request body payload
        payload_body = self.rfile.read(content_length)

        # 2. Cryptographic Validation Layer via HMAC-SHA256
        if not github_signature:
            print("[SECURITY WARNING] Dropping unauthenticated packet payload.")
            self.send_response(401)
            self.end_headers()
            return

        # Compute the expected cryptographic signature
        computed_hash = hmac.new(WEBHOOK_SECRET, payload_body, hashlib.sha256).hexdigest()
        expected_signature = f"sha256={computed_hash}"

        # Mitigate timing attack vulnerabilities using a constant-time comparison
        if not hmac.compare_digest(expected_signature, github_signature):
            print(f"[SECURITY ALERT] Unauthorized modification attempt detected! Hash mismatch.")
            self.send_response(403)
            self.end_headers()
            return

        # 3. Execution & Task Automated Recording Matrix
        self.send_response(200)
        self.end_headers()

        try:
            data = json.loads(payload_body.decode('utf-8'))
            self.execute_automated_task(event_type, data)
        except Exception as e:
            print(f"[ERROR] Failed to process verified payload block: {str(e)}")

    def execute_automated_task(self, event, payload):
        """Triggers an automatic milestone log entry based on verified event insights."""
        timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat()
        repo_name = payload.get('repository', {}).get('full_name', 'DEMIEN-CAPSULECRAFT')
        
        # Determine the action variant
        if event == 'push':
            commit_msg = payload.get('head_commit', {}).get('message', 'No commit text')
            task_description = f"Repository Push Sync: {commit_msg}"
        elif event == 'pull_request':
            action = payload.get('action', 'opened')
            pr_title = payload.get('pull_request', {}).get('title', 'Untitled PR')
            task_description = f"PR Automation [{action.upper()}]: {pr_title}"
        else:
            task_description = f"Omnidirectional Signal Activity: {event}"

        # Generate unique identifier token for the task execution record
        record_id = hashlib.sha256(f"{timestamp}-{event}".encode()).hexdigest()[:12]
        
        log_payload = {
            "record_id": record_id,
            "timestamp": timestamp,
            "repository": repo_name,
            "event_type": event,
            "execution_summary": task_description,
            "hmac_verified": True
        }

        # Persist data permanently into your logging architecture sub-layer
        log_file = os.path.join(LOG_DIR, f"execution_{record_id}.json")
        with open(log_file, 'w') as f:
            json.dump(log_payload, f, indent=4)

        print(f"[\u2713 HMAC SECURE] [{timestamp}] Event '{event.upper()}' verified. Logged under ID: {record_id}")


def run_webhook_listener(port=4567):
    server_address = ('', port)
    httpd = HTTPServer(server_address, GitHubWebhookHandler)
    print(f"[TUNNEL TERMINAL ACTIVATED] Listening for authenticated payloads on port {port}...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[SYSTEM SYSTEM TERMINATED] Webhook listener shutting down safely.")

if __name__ == "__main__":
    run_webhook_listener()
    run_webhook_listener()
