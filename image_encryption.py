from PIL import Image

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]

            # Simple encryption logic
            pixels[i, j] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    img.save("encrypted_image.png")
    print("Encrypted image saved as encrypted_image.png")


def decrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]

            # Reverse encryption
            pixels[i, j] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    img.save("decrypted_image.png")
    print("Decrypted image saved as decrypted_image.png")


# ===== Main Program =====
print("=== Image Encryption Tool ===")

print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter choice: ")
image_path = input("Enter image path: ")
key = int(input("Enter key (number): "))

if choice == '1':
    encrypt_image(image_path, key)

elif choice == '2':
    decrypt_image(image_path, key)

else:
    print("Invalid choice!")