#!/usr/bin/env python3
import json, os, hashlib, subprocess
from datetime import datetime, timezone

NDA_LEGAL_TEXT = "LUCIIO SOVEREIGN UMBRELLA TRUST - MUTUAL NDA CLAUSE (v2)"
POA_LEGAL_TEXT = "LUCIIO SOVEREIGN UMBRELLA TRUST - SOVEREIGN POA CLAUSE (v2)"

class SovereignRegistryEngine:
    def __init__(self, target_dir="trust_registry"):
        self.target_dir = target_dir
        self._ensure_environment()
    def _ensure_environment(self):
        if not os.path.exists(self.target_dir): os.makedirs(self.target_dir)
        gitkeep = os.path.join(self.target_dir, ".gitkeep")
        if not os.path.exists(gitkeep):
            with open(gitkeep, "w") as f: f.write("")
    def generate_deterministic_uid(self, git_handle, bio_signature):
        payload = f"{git_handle}:{bio_signature}".encode("utf-8")
        return hashlib.sha256(payload).hexdigest()[:16]
    def deploy_manifest(self, git_handle, bio_signature, accepts_nda=False, accepts_poa=False):
        if not accepts_nda or not accepts_poa: return None
        node_id = self.generate_deterministic_uid(git_handle, bio_signature)
        full_path = os.path.join(self.target_dir, f"member_{node_id}.json")
        manifest_data = {
            "entity_header": "Luciio Sovereign Umbrella Trust",
            "node_identifier": node_id,
            "git_handle": git_handle,
            "telemetry_verification_hash": bio_signature,
            "compliance_matrix": {"NDA_signature_state": "VERIFIED_AND_BOUND", "POA_authority_state": "GRANTED_LIMITED_POWERS"},
            "epoch_timestamp": int(datetime.now(timezone.utc).timestamp()),
            "status": "ACTIVE_NODE_PROVISIONED"
        }
        with open(full_path, "w") as out_file: json.dump(manifest_data, out_file, indent=4)
        print(f"[+] Compliance Token minted: {full_path}")
        return full_path
    def auto_commit_node(self, file_path):
        try:
            subprocess.run(["git", "add", file_path], check=True, capture_output=True)
            commit_msg = f"core: anchor sovereign compliance manifest for node {os.path.basename(file_path)}"
            subprocess.run(["git", "commit", "-m", commit_msg], check=True, capture_output=True)
            print("[+] Local Git tree synchronized.")
        except Exception as e: print(f"[!] Git error: {e}")

if __name__ == "__main__":
    engine = SovereignRegistryEngine()
    generated = engine.deploy_manifest("SUPRANODE00", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855", True, True)
    if generated: engine.auto_commit_node(generated)
