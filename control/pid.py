class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral = 0
        self.previous_error = 0

    def compute(self, setpoint, measurement, dt):

        error = setpoint - measurement

        self.integral += error * dt

        derivative = (
            error - self.previous_error
        ) / dt

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        self.previous_error = error

        return output


if __name__ == "__main__":

    pid = PID(1.0, 0.1, 0.01)

    setpoint = 100
    measurement = 80
    dt = 1

    output = pid.compute(
        setpoint,
        measurement,
        dt
    )

    print("PID Controller")
    print("Setpoint:", setpoint)
    print("Measurement:", measurement)
    print("PID Output:", output)
