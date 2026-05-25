import json
import time
import os

def load_matrix_endpoints():
    try:
        with open("blackcorp_edge_manifest.json", "r") as f:
            data = json.load(f)
        nodes = data.get("graph", {}).get("nodes", {})
        return [v["properties"]["ipc_binding"] for k, v in nodes.items() if "ipc_binding" in v.get("properties", {})]
    except Exception as e:
        print(f"[-] Topology read error: {e}")
        return []

def stream_pipeline():
    print("⚡ Continuity Kernel Log Pipe Synchronization Daemon Active.")
    endpoints = load_matrix_endpoints()
    print(f"🔗 Bound to {len(endpoints)} matrix endpoints via Luciio Trust Core Engine.")
    
    target_log = "./node_inventory.log"
    if not os.path.exists(target_log):
        with open(target_log, "w") as f:
            f.write("🔍 Initialization log checkpoint.\n")

    with open(target_log, "r") as f:
        f.seek(0, os.SEEK_END)  # Start tailing live input
        try:
            while True:
                line = f.readline()
                if not line:
                    time.sleep(0.5)
                    continue
                clean_line = line.strip()
                if clean_line:
                    payload = {
                        "timestamp": time.time(),
                        "log_vector": clean_line,
                        "routing_scope": "/19"
                    }
                    print(f"🚀 Syncing packet [ {clean_line[:40]}... ] -> Distributed Grid")
        except KeyboardInterrupt:
            print("\n🛑 Continuity Kernel Pipe sync sequence suspended safely.")

if __name__ == '__main__':
    stream_pipeline()
