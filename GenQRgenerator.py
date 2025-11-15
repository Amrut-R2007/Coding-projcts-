import qrcode 
url=input("Enter the URL : ").strip()
path=""  # Enter the path where u want the qrcode to be saved and directories seperated by \\
qr=qrcode.QRCode()
qr.add_data(url)
img=qr.make_image()
img.save(path)
print("QR Code generated !")