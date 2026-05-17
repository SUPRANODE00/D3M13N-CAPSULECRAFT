import time
from signal_pll import SignalPhaseLockedLoop

pll = SignalPhaseLockedLoop(nominal_interval=1.0, kp=0.2, ki=0.04)
base_time = time.time()
print(f"Initial sleep window: {pll.fetch_window()}s")

for step in range(1, 6):
    base_time += 1.08
    updated_sleep = pll.synchronize_clocks(base_time)
    print(f"Step {step} | Packet delta: 1.08s | Adjusted sleep window: {updated_sleep:.4f}s")
