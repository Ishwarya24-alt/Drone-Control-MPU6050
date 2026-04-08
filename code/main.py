import smbus2
import time
import math

# MPU6050 setup
bus = smbus2.SMBus(1)
MPU_ADDR = 0x68

# Wake up sensor
bus.write_byte_data(MPU_ADDR, 0x6B, 0)

# Create CSV file
file = open("drone_data_final.csv", "w")
file.write("time,ax,ay,az,pitch,roll,vx,vy,vz,max_v,jx,jy,jz\n")

# Function to read raw data
def read_raw(reg):
    high = bus.read_byte_data(MPU_ADDR, reg)
    low = bus.read_byte_data(MPU_ADDR, reg+1)
    val = (high << 8) | low
    if val > 32767:
        val -= 65536
    return val

# Initialize variables
vx = vy = vz = 0
max_v = 0

prev_ax = prev_ay = prev_az = 0
prev_time = time.time()

# Low-pass filter
f_ax = f_ay = f_az = 0
alpha = 0.7

print("Starting MPU6050 data logging...")

while True:
    current_time = time.time()
    dt = current_time - prev_time
    prev_time = current_time

    if dt <= 0:
        continue

    # Read accelerometer (g units)
    ax = read_raw(0x3B) / 16384.0
    ay = read_raw(0x3D) / 16384.0
    az = read_raw(0x3F) / 16384.0

    # Calculate orientation
    pitch = math.atan2(ax, math.sqrt(ay**2 + az**2)) * 180 / math.pi
    roll  = math.atan2(ay, math.sqrt(ax**2 + az**2)) * 180 / math.pi

    # Remove gravity component
    g_x = math.sin(math.radians(pitch))
    g_y = math.sin(math.radians(roll))
    g_z = math.cos(math.radians(pitch)) * math.cos(math.radians(roll))

    ax -= g_x
    ay -= g_y
    az -= g_z

    # Convert to m/s²
    ax_m = ax * 9.81
    ay_m = ay * 9.81
    az_m = az * 9.81

    # Apply low-pass filter
    f_ax = alpha * f_ax + (1 - alpha) * ax_m
    f_ay = alpha * f_ay + (1 - alpha) * ay_m
    f_az = alpha * f_az + (1 - alpha) * az_m

    # Remove small noise
    if abs(f_ax) < 0.2: f_ax = 0
    if abs(f_ay) < 0.2: f_ay = 0
    if abs(f_az) < 0.2: f_az = 0

    # Velocity calculation
    vx += f_ax * dt
    vy += f_ay * dt
    vz += f_az * dt

    # Drift correction
    if abs(f_ax) < 0.1 and abs(f_ay) < 0.1 and abs(f_az) < 0.1:
        vx *= 0.9
        vy *= 0.9
        vz *= 0.9

    # Total velocity
    v_total = math.sqrt(vx**2 + vy**2 + vz**2)

    # Track maximum velocity
    if v_total > max_v:
        max_v = v_total

    # Jerk calculation
    jx = (f_ax - prev_ax) / dt
    jy = (f_ay - prev_ay) / dt
    jz = (f_az - prev_az) / dt

    prev_ax, prev_ay, prev_az = f_ax, f_ay, f_az

    # Print output
    print(f"P:{pitch:6.2f} R:{roll:6.2f} | A:{f_ax:6.2f},{f_ay:6.2f},{f_az:6.2f} | V:{v_total:6.2f}")

    # Save to CSV
    file.write(f"{current_time},{f_ax},{f_ay},{f_az},{pitch},{roll},{vx},{vy},{vz},{max_v},{jx},{jy},{jz}\n")
    file.flush()

    time.sleep(0.066)  # ~15 Hz