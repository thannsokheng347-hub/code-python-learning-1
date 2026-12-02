import time
import serial
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.ticker import MultipleLocator
from collections import deque

# --- CONFIGURATION ---
SERIAL_PORT = 'COM8'
BAUD_RATE = 115200
WINDOW_SIZE = 300      # ~2.4 seconds of ECG paper

ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.05)
time.sleep(2)          # Wait for Arduino to reset cleanly
ser.reset_input_buffer()

data = deque([512] * WINDOW_SIZE, maxlen=WINDOW_SIZE)
last_beat_time = 0
bpm = 0
leads_off = False

# --- HOSPITAL ECG PAPER STYLING ---
fig, ax = plt.subplots(figsize=(12, 5.5))
fig.patch.set_facecolor('#fff5f5')
ax.set_facecolor('#fffafa')

# Major & Minor Hospital ECG Grid Lines (Pink/Red)
ax.xaxis.set_major_locator(MultipleLocator(25))  # 0.2s major grid
ax.xaxis.set_minor_locator(MultipleLocator(5))   # 0.04s minor grid
ax.yaxis.set_major_locator(MultipleLocator(100))
ax.yaxis.set_minor_locator(MultipleLocator(20))

ax.grid(which='major', color='#e57373', linestyle='-', linewidth=0.9, alpha=0.7)
ax.grid(which='minor', color='#ffcdd2', linestyle='-', linewidth=0.5, alpha=0.6)
ax.tick_params(labelbottom=False, labelleft=False, length=0)

# Hospital Trace Line (Dark Charcoal/Black)
line, = ax.plot(range(WINDOW_SIZE), list(data), color='#1b1b1b', linewidth=1.8)

# Hospital Monitor Header Text
header_text = ax.text(0.01, 1.03, "LEAD II  |  25 mm/s  |  10 mm/mV",
                      transform=ax.transAxes, fontsize=11, fontweight='bold', color='#b71c1c')
bpm_text = ax.text(0.99, 1.03, "HR: -- BPM", transform=ax.transAxes,
                   fontsize=13, fontweight='bold', color='#1b5e20', ha='right')
status_text = ax.text(0.5, 0.5, "CHECK ELECTRODES (LEADS OFF)", transform=ax.transAxes,
                      fontsize=15, fontweight='bold', color='#d32f2f', ha='center', va='center',
                      bbox=dict(boxstyle='round,pad=0.5', facecolor='white', edgecolor='#d32f2f'),
                      visible=False)

# Wave Labels (P, Q, R, S, T, U)
labels = {}
for wave in ['P', 'Q', 'R', 'S', 'T', 'U']:
    labels[wave] = ax.text(0, 0, wave, fontsize=11, fontweight='bold',
                           ha='center', va='center', color='#0d47a1', visible=False)

def update(frame):
    global last_beat_time, bpm, leads_off

    while ser.in_waiting:
        try:
            raw = ser.readline().decode('utf-8', errors='ignore').strip()
            if raw == "-1":
                leads_off = True
                data.append(512)
            elif raw.isdigit():
                val = int(raw)
                if 0 <= val <= 1023:
                    leads_off = False
                    data.append(val)
        except ValueError:
            pass

    y = np.array(data)
    line.set_ydata(y)
    status_text.set_visible(leads_off)

    # Auto-scale vertically while keeping grid proportional
    y_min, y_max = np.min(y), np.max(y)
    span = max(120, (y_max - y_min) * 1.4)
    center = (y_max + y_min) / 2
    ax.set_ylim(center - span / 2, center + span / 2)

    # Detect main R-peak in center window
    search_zone = y[55:210]
    r_idx = 55 + int(np.argmax(search_zone))
    baseline = np.median(y)

    if not leads_off and y[r_idx] > baseline + 40:
        # Calculate BPM when a new beat crosses the center mark
        if 145 <= r_idx <= 155:
            now = time.time()
            if 0.3 < (now - last_beat_time) < 2.0:
                bpm = int(60 / (now - last_beat_time))
                bpm_text.set_text(f"HR: {bpm} BPM")
            last_beat_time = now

        p_idx = r_idx - 35 + int(np.argmax(y[r_idx - 35 : r_idx - 10]))
        q_idx = r_idx - 10 + int(np.argmin(y[r_idx - 10 : r_idx]))
        s_idx = r_idx + int(np.argmin(y[r_idx : r_idx + 12]))
        t_idx = r_idx + 18 + int(np.argmax(y[r_idx + 18 : r_idx + 55]))
        u_idx = r_idx + 56 + int(np.argmax(y[r_idx + 56 : r_idx + 78]))

        offset = span * 0.07
        positions = {
            'P': (p_idx, y[p_idx] + offset),
            'Q': (q_idx, y[q_idx] - offset),
            'R': (r_idx, y[r_idx] + offset),
            'S': (s_idx, y[s_idx] - offset),
            'T': (t_idx, y[t_idx] + offset),
            'U': (u_idx, y[u_idx] + offset),
        }
        for wave, (xp, yp) in positions.items():
            labels[wave].set_position((xp, yp))
            labels[wave].set_visible(True)
    else:
        for wave in labels:
            labels[wave].set_visible(False)

    return [line, bpm_text, status_text] + list(labels.values())

ani = FuncAnimation(fig, update, interval=20, blit=True, cache_frame_data=False)
plt.tight_layout()
plt.show()
