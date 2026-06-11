import json
from datetime import datetime, timezone

def dissect_telemetry(raw_stream):
    payload = json.loads(raw_stream)
    
    # Forensic Time Extraction
    raw_ts = payload["timestamp"]
    dt_object = datetime.fromtimestamp(raw_ts, tz=timezone.utc)
    
    print(f"--- INGRESS TELEMETRY FORENSICS ---")
    print(f"Raw Epoch Timestamp: {raw_ts}")
    print(f"System ISO Timestamp: {dt_object.isoformat()}")
    print(f"Target Coordinate Vector: ({payload['latitude']}, {payload['longitude']})")
    
    return payload

if __name__ == "__main__":
    stream_data = '{"timestamp": 1781130549.0459607, "latitude": 45.10618805996804, "longitude": -122.679787058704}'
    dissect_telemetry(stream_data)
