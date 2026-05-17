import math
import json
import socket
import sys

# --- CONFIGURATION CORES ---
SHIELD_CENTER_LAT = 29.7633
SHIELD_CENTER_LON = -95.3633
SHIELD_RADIUS_KM = 5.0      # Operational sweep radius threshold
LISTEN_PORT = 9001          # Local telemetry ingress port

def compute_spatial_radius(lat2, lon2):
    """
    Calculates the exact distance from the shield center point 
    using the Haversine metric framework.
    """
    # Earth's radius in kilometers
    R = 6371.0 
    
    lat1_rad = math.radians(SHIELD_CENTER_LAT)
    lon1_rad = math.radians(SHIELD_CENTER_LON)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad
    
    # Haversine matrix mapping
    a = math.sin(delta_lat / 2)**2 + \
        math.cos(lat1_rad) * math.cos(lat2_rad) * \
        math.sin(delta_lon / 2)**2
        
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    distance = R * c
    return distance

def initialize_shield():
    """
    Establishes the socket gate to process incoming telemetry streams.
    """
    shield_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    shield_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        shield_socket.bind(('127.0.0.1', LISTEN_PORT))
        shield_socket.listen(5)
        print(f"[+] RADIUS SWEEP SHIELD ACTIVATED")
        print(f"[+] Center Axis Vector: [{SHIELD_CENTER_LAT}, {SHIELD_CENTER_LON}]")
        print(f"[+] Perimeter Domain Boundary: {SHIELD_RADIUS_KM} KM")
        print(f"[+] Monitoring ingress stream on port {LISTEN_PORT}...\n")
    except Exception as e:
        print(f"[-] Shield initialization failure: {e}")
        sys.exit(1)

    while True:
        try:
            session, origin = shield_socket.accept()
            packet = session.recv(1024).decode('utf-8')
            if not packet:
                continue
                
            # Expected incoming telemetry payload syntax: {"lat": 29.7650, "lon": -95.3620}
            telemetry_data = json.loads(packet)
            signal_lat = float(telemetry_data['lat'])
            signal_lon = float(telemetry_data['lon'])
            
            # Execute radius calculation
            current_range = compute_spatial_radius(signal_lat, signal_lon)
            
            print(f"[.] Signal Intercepted | Origin: {origin[0]} | Calculated Range: {current_range:.4f} KM")
            
            if current_range <= SHIELD_RADIUS_KM:
                print(f"[ MATCH ] Signal within boundary. Telemetry framework synchronized.")
                session.send(b"SIGNAL_ACCEPTED_SYNC_VALID\n")
            else:
                print(f"[ SHIELD TRIP ] Boundary breach detected. Dropping unauthorized signal vector.")
                session.send(b"SIGNAL_REJECTED_OUT_OF_BOUNDS\n")
                
            session.close()
            
        except (json.JSONDecodeError, KeyError, ValueError):
            print(f"[-] Non-compliant telemetry format or corrupt frame dropped.")
            session.close()
        except KeyboardInterrupt:
            print("\n[-] Deactivating radius sweep shield. Clearing telemetry maps.")
            shield_socket.close()
            break

if __name__ == "__main__":
    initialize_shield()
