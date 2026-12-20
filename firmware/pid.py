class PIDController:
    def __init__(self, Kp=1.2, Ki=0.4, Kd=0.0, output_limits=(-100, 100)):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.output_limits = output_limits
        self.prev_error = 0.0
        self.integral = 0.0

    def compute(self, setpoint, measured, dt=0.01):
        error = setpoint - measured
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        output = self.Kp * error + self.Ki * self.integral + self.Kd * derivative
        
        # Anti-windup
        if abs(output) >= self.output_limits[1]:
            self.integral -= error * dt
            
        output = max(self.output_limits[0], min(self.output_limits[1], output))
        self.prev_error = error
        return output
