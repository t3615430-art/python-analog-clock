import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
from datetime import datetime

fig, ax = plt.subplots(figsize=(6,6))
ax.set_xlim(-1.3, 1.3)
ax.set_ylim(-1.3, 1.3)
ax.set_aspect('equal')
ax.axis('off')
ax.set_facecolor('black')
fig.patch.set_facecolor('black')

# Циферблат
circle = plt.Circle((0,0), 1, color='white', fill=False, linewidth=2)
ax.add_patch(circle)

for i in range(12):
    angle = np.radians(90 - i*30)
    x, y = 0.85*np.cos(angle), 0.85*np.sin(angle)
    ax.text(x, y, str(i if i>0 else 12), 
            ha='center', va='center', 
            color='white', fontsize=12, fontweight='bold')

hour_hand, = ax.plot([], [], 'white', linewidth=4)
min_hand, = ax.plot([], [], 'cyan', linewidth=2)
sec_hand, = ax.plot([], [], 'red', linewidth=1)
time_text = ax.text(0, -1.15, '', ha='center', color='white', fontsize=10)

def update(frame):
    now = datetime.now()
    h, m, s = now.hour % 12, now.minute, now.second
    
    ha = np.radians(90 - (h*30 + m*0.5))
    ma = np.radians(90 - m*6)
    sa = np.radians(90 - s*6)
    
    hour_hand.set_data([0, 0.5*np.cos(ha)], [0, 0.5*np.sin(ha)])
    min_hand.set_data([0, 0.7*np.cos(ma)], [0, 0.7*np.sin(ma)])
    sec_hand.set_data([0, 0.9*np.cos(sa)], [0, 0.9*np.sin(sa)])
    time_text.set_text(now.strftime('%H:%M:%S'))
    
    return hour_hand, min_hand, sec_hand, time_text

ani = animation.FuncAnimation(fig, update, interval=1000)
plt.show()
