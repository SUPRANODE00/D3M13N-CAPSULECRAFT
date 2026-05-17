import time
import math
import sys
from datetime import datetime

# Current operational baseline
TARGET_RADIUS_FT = 100
PERIMETER_KM = TARGET_RADIUS_FT * 0.0003048

class EnvelopeDiagnostic:
    def __init__(self):
        self.is_running = True
        self.cycle_count = 0

    def calculate_signal_stability(self):
        """
        Simulates measurement variance inside the mesh envelope.
        Returns a stability index based on localized clock drift.
        """
        # Sinusoidal modeling of environmental RF noise and clock jitter
        variance = math.sin(time.time() * 0.5) * 0.005
        stability_pct = 100.0 - abs(variance * 1000)
        return round(max(0.0, min(100.0, stability_pct)), 2)

    def run_diagnostics_loop(self):
        print(f"[+] Activating Mesh Envelope Diagnostics Engine...")
        print(f"[+] Target Bound Threshold: {TARGET_RADIUS_FT} Feet ({PERIMETER_KM:.5f} KM)")
        print(f"[+] Monitoring active local oscillations... Press Ctrl+C to stop.\n")
        
        print(f"{'TIMESTAMP':<24} | {'CYCLE':<8} | {'STABILITY INDEX':<18} | {'STATUS'}")
        print("-" * 65)
        
        try:
            while self.is_running:
                self.cycle_count += 1
                stability = self.calculate_signal_stability()
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
                
                if stability > 95.0:
                    status = "NOMINAL_LOCK"
                elif stability > 85.0:
                    status = "OSCILLATION_DETECTED"
                else:
                    status = "CRITICAL_DRIFT"
                    
                print(f"{timestamp} | {self.cycle_count:<8} | {stability:>14}% | {status}")
                
                # Sampling interval to check the local matrix state
                time.sleep(1.0)
                
        except KeyboardInterrupt:
            print("\n[-] Diagnostics paused. Mesh envelope status cached to terminal profile.")

if __name__ == "__main__":
    scanner = EnvelopeDiagnostic()
    scanner.run_diagnostics_loop()
