import sys
import os
import time

# Ensure your existing imports (math, random, json, etc.) are at the top

def run_tracker_loop():
    # This represents your existing tracking or generation logic
    while True:
        # Your print operations that emit the telemetry lines
        print("2026-05-16 12:54:00 | Zone_1_Pasadena | NOMINAL_LOCK")
        time.sleep(1)

if __name__ == '__main__':
    try:
        run_tracker_loop()
    except KeyboardInterrupt:
        # Handle manual user cancellation cleanly
        sys.exit(0)
    except BrokenPipeError:
        # Redirect stdout to devnull when a downstream pipe (awk/sed) terminates early
        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, sys.stdout.fileno())
        sys.exit(0)
