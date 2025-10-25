from rembg import remove
from PIL import Image
import os


input_path = input("Enter full path of the image you want to remove background from:\n> ").strip('"')

if not os.path.exists(input_path):
    print(" File not found! Please check your path.")
    exit()

os.makedirs("output", exist_ok=True)


print(" Removing background, please wait...")

with Image.open(input_path) as img:
    output = remove(img)
    file_name = os.path.basename(input_path).split('.')[0]
    output_path = f"output/{file_name}_no_bg.png"
    output.save(output_path)
    output.show()

print(f" Done! Saved to {output_path}")
