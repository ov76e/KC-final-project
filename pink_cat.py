from PIL import Image, ImageDraw
import math

# Create a new image with a white background
width, height = 800, 600
image = Image.new('RGB', (width, height), 'white')
draw = ImageDraw.Draw(image)

# Define pink color palette
pink_main = (255, 182, 193)  # Light pink
pink_dark = (255, 105, 180)  # Hot pink
pink_nose = (255, 20, 147)   # Deep pink
white = (255, 255, 255)
black = (0, 0, 0)

# Draw cat body (ellipse)
body_x, body_y = 400, 400
draw.ellipse([body_x - 120, body_y - 80, body_x + 120, body_y + 80], fill=pink_main, outline=pink_dark, width=2)

# Draw cat head (circle)
head_x, head_y = 400, 250
draw.ellipse([head_x - 100, head_y - 90, head_x + 100, head_y + 90], fill=pink_main, outline=pink_dark, width=2)

# Draw ears (triangles)
# Left ear
ear_left = [(head_x - 80, head_y - 70), (head_x - 50, head_y - 140), (head_x - 20, head_y - 70)]
draw.polygon(ear_left, fill=pink_main, outline=pink_dark)
# Inner left ear
inner_ear_left = [(head_x - 70, head_y - 75), (head_x - 50, head_y - 120), (head_x - 30, head_y - 75)]
draw.polygon(inner_ear_left, fill=pink_dark)

# Right ear
ear_right = [(head_x + 20, head_y - 70), (head_x + 50, head_y - 140), (head_x + 80, head_y - 70)]
draw.polygon(ear_right, fill=pink_main, outline=pink_dark)
# Inner right ear
inner_ear_right = [(head_x + 30, head_y - 75), (head_x + 50, head_y - 120), (head_x + 70, head_y - 75)]
draw.polygon(inner_ear_right, fill=pink_dark)

# Draw eyes
# Left eye
draw.ellipse([head_x - 50, head_y - 30, head_x - 20, head_y + 10], fill=white, outline=black, width=2)
draw.ellipse([head_x - 42, head_y - 15, head_x - 28, head_y + 5], fill=black)
# Right eye
draw.ellipse([head_x + 20, head_y - 30, head_x + 50, head_y + 10], fill=white, outline=black, width=2)
draw.ellipse([head_x + 28, head_y - 15, head_x + 42, head_y + 5], fill=black)

# Draw nose (triangle)
nose = [(head_x - 10, head_y + 20), (head_x + 10, head_y + 20), (head_x, head_y + 35)]
draw.polygon(nose, fill=pink_nose)

# Draw mouth
draw.arc([head_x - 30, head_y + 25, head_x - 5, head_y + 50], 0, 180, fill=black, width=2)
draw.arc([head_x + 5, head_y + 25, head_x + 30, head_y + 50], 0, 180, fill=black, width=2)

# Draw whiskers
whisker_length = 60
# Left whiskers
draw.line([head_x - 50, head_y + 25, head_x - 50 - whisker_length, head_y + 15], fill=black, width=2)
draw.line([head_x - 50, head_y + 30, head_x - 50 - whisker_length, head_y + 30], fill=black, width=2)
draw.line([head_x - 50, head_y + 35, head_x - 50 - whisker_length, head_y + 45], fill=black, width=2)
# Right whiskers
draw.line([head_x + 50, head_y + 25, head_x + 50 + whisker_length, head_y + 15], fill=black, width=2)
draw.line([head_x + 50, head_y + 30, head_x + 50 + whisker_length, head_y + 30], fill=black, width=2)
draw.line([head_x + 50, head_y + 35, head_x + 50 + whisker_length, head_y + 45], fill=black, width=2)

# Draw front legs
draw.ellipse([body_x - 80, body_y + 40, body_x - 40, body_y + 140], fill=pink_main, outline=pink_dark, width=2)
draw.ellipse([body_x + 40, body_y + 40, body_x + 80, body_y + 140], fill=pink_main, outline=pink_dark, width=2)

# Draw tail (curved)
tail_points = []
for i in range(20):
    angle = math.pi * i / 19
    x = body_x - 120 + math.cos(angle + math.pi) * 80
    y = body_y - 60 + math.sin(angle) * 60
    tail_points.append((x, y))
draw.line(tail_points, fill=pink_dark, width=15, joint='curve')

# Save the image
image.save('/vercel/sandbox/pink_cat.png')
print("Pink cat image generated successfully: pink_cat.png")
