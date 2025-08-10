from PIL import Image
# Load the image
img = Image.open("img.jpg")  # Replace with your image path

# Get image size
width, height = img.size

# Convert to editable RGB mode (in case it's not)
img = img.convert("RGB")

# Load pixel data
pixels = img.load()

# Set the left quarter to black
for x in range(width // 2):
    for y in range(height//2):
        pixels[x, y] = (0, 0, 0)  # Black RGB

# Save the modified image
img.save("output.jpg")

print("Image saved as output.jpg")
