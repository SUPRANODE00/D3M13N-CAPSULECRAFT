import math
import json
import socket
import sys
from datetime import datetime

# --- KML-EXTRACTED OPERATIONAL BOUNDARIES ---
TRACKING_ZONES = {
    "Zone_1_Pasadena": {"lat": 29.692172, "lon": -95.202800},
    "Zone_2_South_Houston": {"lat": 29.678991, "lon": -95.254857},
    "Zone_3_Hobby_Perimeter": {"lat": 29.639830, "lon": -95.252705},
    "Zone_4_Central_Houston": {"lat": 29.816038, "lon": -95.457696},
    "Zone_5_Spring_Branch": {"lat": 29.783210, "lon": -95.518394}
}

PERIMETER_KM = 0.03048  # Hardcoded 100-foot sweep radius
INGRESS_PORT = 9002
FORENSICS_LOG = "kml_forensics_shadow.log"

def shadow_capture(address, raw_data, zone_distances, status, breached_zone):
    """
    Immutable forensic recording mechanism. Writes unedited packet traffic,
    network signatures, and multi-zone spatial logs to disk.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    log_entry = {
        "timestamp": timestamp,
        "client_ip": address[0],
        "client_port": address[1],
        "raw_payload": raw_data.strip(),
        "zone_calculations_km": {k: round(v, 5) for k, v in zone_distances.items()} if zone_distances else "N/A",
        "breached_zone": breached_zone,
        "gate_status": status
    }
    try:
        with open(FORENSICS_LOG, "a") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception as e:
        print(f"[-] Critical Forensic Shadow Logging Error: {e}")

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371.0  # Earth's radius in kilometers
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2)**2 + \
        math.cos(phi1) * math.cos(phi2) * \
        math.sin(delta_lambda / 2)**2
        
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def start_kml_gateway():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind(('127.0.0.1', INGRESS_PORT))
        server.listen(5)
        print(f"[+] Multi-Zone KML Forensic Gateway Online (Port {INGRESS_PORT})")
        print(f"[+] Loaded {len(TRACKING_ZONES)} spatial tracking anchors from KML data.")
        print(f"[+] Operational Sweep Radius: 100 Feet per zone.")
        print(f"[+] Tracking Log Stream: {FORENSICS_LOG}\n")
    except Exception as e:
        print(f"[-] Network bind failure: {e}")
        sys.exit(1)

    while True:
        try:
            connection, address = server.accept()
            raw_packet = connection.recv(1024).decode('utf-8')
            if not raw_packet:
                shadow_capture(address, "NULL_HANDSHAKE", None, "REJECTED_EMPTY", "None")
                connection.close()
                continue
                
            try:
                data = json.loads(raw_packet)
                incoming_lat = float(data['lat'])
                incoming_lon = float(data['lon'])
                
                # Scan distance against all loaded KML reference points
                distances = {}
                breached_zone = "None"
                status = "OUT_OF_RANGE"
                
                for zone_name, coords in TRACKING_ZONES.items():
                    dist = calculate_distance(coords['lat'], coords['lon'], incoming_lat, incoming_lon)
                    distances[zone_name] = dist
                    if dist <= PERIMETER_KM:
                        status = "ALERT_TRIGGERED"
                        breached_zone = zone_name
                
                # Dispatch real-time wire response to terminal link
                response_str = f"{status} | Breached: {breached_zone}\n"
                connection.send(response_str.encode())
                
                # Commit full entry directly to immutable ledger
                shadow_capture(address, raw_packet, distances, status, breached_zone)
                
            except (json.JSONDecodeError, KeyError, ValueError):
                shadow_capture(address, raw_packet, None, "ERROR_MALFORMED_JSON", "None")
                connection.send(b"MALFORMED_STREAM_REJECTED\n")
                
            connection.close()
            
        except KeyboardInterrupt:
            print("\n[-] Shutting down tracking framework. Forensic ledger cleanly detached.")
            server.close()
            break

if __name__ == "__main__":
    start_kml_gateway()
