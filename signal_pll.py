import time

class SignalPhaseLockedLoop:
    def __init__(self, nominal_interval=1.0, kp=0.15, ki=0.02):
        self.kp = kp
        self.ki = ki
        self.nominal_interval = nominal_interval
        self.dynamic_sleep = nominal_interval
        self.integral_error = 0.0
        self.last_reference_time = time.time()

    def synchronize_clocks(self, reference_timestamp):
        actual_interval = reference_timestamp - self.last_reference_time
        self.last_reference_time = reference_timestamp
        phase_error = actual_interval - self.nominal_interval
        self.integral_error = max(min(self.integral_error + phase_error, 0.5), -0.5)
        adjustment = (self.kp * phase_error) + (self.ki * self.integral_error)
        self.dynamic_sleep = self.nominal_interval + adjustment
        self.dynamic_sleep = max(min(self.dynamic_sleep, self.nominal_interval * 1.5), self.nominal_interval * 0.5)
        return self.dynamic_sleep

    def fetch_window(self):
        return self.dynamic_sleep
