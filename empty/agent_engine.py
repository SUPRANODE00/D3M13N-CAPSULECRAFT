[Interface]
# Private authentication key configured for your primary host resource
PrivateKey = USER_LOCAL_GENERATED_PRIVATE_KEY_MASK=
Address = 10.0.0.1/24
ListenPort = 51820

# Clear logging triggers detailing tunnel initialization state
PostUp = echo "[TUNNEL LAYER] Secure Omnidirectional Matrix Mounted at $(date)" >> ./telemetry_logs/network.log
PostDown = echo "[TUNNEL LAYER] Tunnel Dismounted cleanly at $(date)" >> ./telemetry_logs/network.log

[Peer]
# GitHub agent endpoint proxy public key tracking signature
PublicKey = COLLABORATIVE_AGENT_PUBLIC_KEY_MASK=
AllowedIPs = 10.0.0.2/32
# Points to your reverse proxy network gateway to safely relay incoming port 4567 data
Endpoint = remote-agent-gateway.net:51820
PersistentKeepalive = 25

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
