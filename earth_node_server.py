import socket
import json
import threading
import math
import sys

# --- SERVER CONSTANTS ---
BIND_IP = "0.0.0.0"  # Listen on all local network interfaces
BIND_PORT = 9005

# Earth Anchor Target Frame (1205 Witter St, Pasadena, TX)
TARGET_ANCHOR_LAT = 29.76045
TARGET_ANCHOR_LON = -95.36975
GEOFENCE_RADIUS_METERS = 15.24  # Strict 50-foot boundary perimeter

print("=" * 65)
print(f"[+] NODE-EARTH ENCAPSULATING SYSTEM LAYER INITIALIZED")
print(f"[+] Fixed Spatial Anchor: {TARGET_ANCHOR_LAT}, {TARGET_ANCHOR_LON}")
print(f"[+] Active Boundary Radius: {GEOFENCE_RADIUS_METERS} Meters (50 ft)")
print("=" * 65)

def calculate_haversine(lat1, lon1, lat2, lon2):
    """Calculates the exact distance over Earth's curve in meters."""
    R = 6371000  # Radius of Earth in meters
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def process_node_telemetry(raw_data, client_ip):
    """Parses and logs various node sensors into aligned Earth layers."""
    try:
        node_layer = json.loads(raw_data)
        sensor_type = node_layer.get("sensor_type", "Standard_GPS")
        
        print(f"\n[ LAYER INGRESS ] Data block from Node-IP: {client_ip} | Sensor Type: {sensor_type}")

        # LAYER 1: Spatial Proximity Processing
        if "lat" in node_layer and "lon" in node_layer:
            current_lat = node_layer["lat"]
            current_lon = node_layer["lon"]
            
            # Calculate distance to Earth-Node anchor
            distance = calculate_haversine(TARGET_ANCHOR_LAT, TARGET_ANCHOR_LON, current_lat, current_lon)
            print(f" -> [SPATIAL LAYER] Current Node Telemetry: [{current_lat}, {current_lon}]")
            print(f" -> [SPATIAL LAYER] Calculated Range to Anchor: {distance:.2f} Meters")
            
            if distance <= GEOFENCE_RADIUS_METERS:
                print(" [!] ALERT: Spatial node has penetrated the 50ft Earth-matrix boundary!")
                return "GRID_MATRIX_BREACH_ALERT"
            else:
                print(" [.] STATUS: Node operational outside critical boundary perimeter.")
                return "GRID_MATRIX_OUT_OF_RANGE"

        # LAYER 2: Thermal Signature Processing
        elif sensor_type == "LWIR_Thermal" or "peak_temp_c" in node_layer:
            heat_signature = node_layer.get("peak_temp_c", 0.0)
            print(f" -> [THERMAL LAYER] Intercepted Thermal Matrix Signature: {heat_signature}°C")
            
            if heat_signature >= 34.0:
                print(f" [!] ALERT: Active mobile radiating thermal footprint verified ({heat_signature}°C).")
                return "THERMAL_TARGET_VERIFIED"
            return "THERMAL_NOMINAL"

        else:
            print(" [-] UNALIGNED LAYER: Incoming telemetry format could not be verified.")
            return "UNKNOWN_NODE_FORMAT"

    except Exception as e:
        print(f"[-] Node processing anomaly: {e}")
        return "PROCESSING_ERROR"

def handle_client_connection(client_socket, client_address):
    """Handles continuous client-node data pipelines."""
    try:
        raw_payload = client_socket.recv(2048).decode('utf-8').strip()
        if raw_payload:
            # Map node logic to Earth matrix layers
            response_code = process_node_telemetry(raw_payload, client_address[0])
            client_socket.sendall(f"{response_code}\n".encode('utf-8'))
    except Exception as e:
        pass
    finally:
        client_socket.close()

def start_encapsulation_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server.bind((BIND_IP, BIND_PORT))
        server.listen(10)
        print(f"[*] Guard Layer listening actively on infrastructure port: {BIND_PORT}...")
    except Exception as e:
        print(f"[-] Infrastructure link failure: {e}")
        sys.exit(1)

    while True:
        try:
            client_sock, client_addr = server.accept()
            # Hand off data stream to an independent thread to prevent blocking loops
            thread = threading.Thread(target=handle_client_connection, args=(client_sock, client_addr))
            thread.daemon = True
            thread.start()
        except KeyboardInterrupt:
            print("\n[-] Shutting down Earth-Node Encapsulating Layer. Closing sockets.")
            server.close()
            break

if __name__ == "__main__":
    start_encapsulation_server()
