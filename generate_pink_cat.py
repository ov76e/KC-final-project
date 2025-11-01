import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, Ellipse, Polygon, Wedge
import numpy as np

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(10, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.axis('off')
ax.set_facecolor('white')

# Define pink colors
pink_main = '#FFB6C1'  # Light pink
pink_dark = '#FF69B4'  # Hot pink
pink_nose = '#FF1493'  # Deep pink

# Draw cat body
body = Ellipse((5, 3.5), 2.4, 1.6, color=pink_main, ec=pink_dark, linewidth=2)
ax.add_patch(body)

# Draw cat head
head = Circle((5, 6), 1.2, color=pink_main, ec=pink_dark, linewidth=2)
ax.add_patch(head)

# Draw ears
left_ear = Polygon([(4.2, 6.8), (3.8, 7.8), (4.6, 6.8)], color=pink_main, ec=pink_dark, linewidth=2)
ax.add_patch(left_ear)
left_ear_inner = Polygon([(4.25, 6.85), (3.95, 7.5), (4.5, 6.85)], color=pink_dark)
ax.add_patch(left_ear_inner)

right_ear = Polygon([(5.8, 6.8), (6.2, 7.8), (5.4, 6.8)], color=pink_main, ec=pink_dark, linewidth=2)
ax.add_patch(right_ear)
right_ear_inner = Polygon([(5.75, 6.85), (6.05, 7.5), (5.5, 6.85)], color=pink_dark)
ax.add_patch(right_ear_inner)

# Draw eyes
left_eye_white = Circle((4.6, 6.1), 0.2, color='white', ec='black', linewidth=1.5)
ax.add_patch(left_eye_white)
left_pupil = Circle((4.6, 6.05), 0.1, color='black')
ax.add_patch(left_pupil)

right_eye_white = Circle((5.4, 6.1), 0.2, color='white', ec='black', linewidth=1.5)
ax.add_patch(right_eye_white)
right_pupil = Circle((5.4, 6.05), 0.1, color='black')
ax.add_patch(right_pupil)

# Draw nose
nose = Polygon([(4.9, 5.7), (5.1, 5.7), (5, 5.5)], color=pink_nose)
ax.add_patch(nose)

# Draw mouth
mouth_left = np.linspace(4.7, 5, 20)
mouth_left_y = 5.5 - 0.15 * np.sin(np.linspace(0, np.pi, 20))
ax.plot(mouth_left, mouth_left_y, 'k-', linewidth=2)

mouth_right = np.linspace(5, 5.3, 20)
mouth_right_y = 5.5 - 0.15 * np.sin(np.linspace(0, np.pi, 20))
ax.plot(mouth_right, mouth_right_y, 'k-', linewidth=2)

# Draw whiskers
whisker_length = 0.8
# Left whiskers
ax.plot([4.3, 4.3 - whisker_length], [5.75, 5.65], 'k-', linewidth=1.5)
ax.plot([4.3, 4.3 - whisker_length], [5.7, 5.7], 'k-', linewidth=1.5)
ax.plot([4.3, 4.3 - whisker_length], [5.65, 5.75], 'k-', linewidth=1.5)
# Right whiskers
ax.plot([5.7, 5.7 + whisker_length], [5.75, 5.65], 'k-', linewidth=1.5)
ax.plot([5.7, 5.7 + whisker_length], [5.7, 5.7], 'k-', linewidth=1.5)
ax.plot([5.7, 5.7 + whisker_length], [5.65, 5.75], 'k-', linewidth=1.5)

# Draw front legs
left_leg = Ellipse((4.2, 2.5), 0.4, 1.2, color=pink_main, ec=pink_dark, linewidth=2)
ax.add_patch(left_leg)
right_leg = Ellipse((5.8, 2.5), 0.4, 1.2, color=pink_main, ec=pink_dark, linewidth=2)
ax.add_patch(right_leg)

# Draw tail (curved)
tail_x = np.linspace(3.2, 2.5, 30)
tail_y = 3.8 + 0.8 * np.sin(np.linspace(0, np.pi, 30))
ax.plot(tail_x, tail_y, color=pink_dark, linewidth=8, solid_capstyle='round')

# Save the figure
plt.savefig('/vercel/sandbox/pink_cat.png', dpi=150, bbox_inches='tight', facecolor='white')
print("Pink cat image generated successfully: pink_cat.png")
plt.close()
