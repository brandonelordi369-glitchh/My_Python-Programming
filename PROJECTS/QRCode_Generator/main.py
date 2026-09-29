import qrcode

url = input("Enter the url:\n")
file_path = input("Rename for your QR: ")
if not(file_path.endswith(".png")):
    file_path += ".png"

img = qrcode.make(url)
img.save(file_path)
