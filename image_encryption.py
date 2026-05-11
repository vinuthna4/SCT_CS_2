from PIL import Image

def encrypt_image(input_path, output_path, key):
    image = Image.open(input_path)
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y][:3]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[x, y] = (r, g, b)

    image.save(output_path)
    print("Image encrypted successfully!")


def decrypt_image(input_path, output_path, key):
    image = Image.open(input_path)
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y][:3]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[x, y] = (r, g, b)

    image.save(output_path)
    print("Image decrypted successfully!")


print("Image Encryption Tool")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice (1 or 2): ")
input_file = input("Enter input image name: ")
output_file = input("Enter output image name: ")
key = int(input("Enter key value: "))

if choice == "1":
    encrypt_image(input_file, output_file, key)

elif choice == "2":
    decrypt_image(input_file, output_file, key)

else:
    print("Invalid choice")