import time
import math

class MeshPhaseLockedLoop:
    def __init__(self, target_phase_offset=0.0, kp=0.1, ki=0.01):
        self.kp = kp
        self.ki = ki
        self.target_offset = target_phase_offset
        self.integral_error = 0.0
        self.last_mesh_time = time.time()
        self.nominal_interval = 1.0
        self.dynamic_sleep = self.nominal_interval

    def update_phase(self, actual_mesh_timestamp):
        current_time = actual_mesh_timestamp
        measured_interval = current_time - self.last_mesh_time
        self.last_mesh_time = current_time
        phase_error = (measured_interval - self.nominal_interval) - self.target_offset
        self.integral_error += phase_error
        self.integral_error = max(min(self.integral_error, 0.5), -0.5)
        adjustment = (self.kp * phase_error) + (self.ki * self.integral_error)
        self.dynamic_sleep = self.nominal_interval + adjustment
        self.dynamic_sleep = max(min(self.dynamic_sleep, self.nominal_interval * 1.5), self.nominal_interval * 0.5)
        return self.dynamic_sleep

    def get_sleep_duration(self):
        return self.dynamic_sleep
