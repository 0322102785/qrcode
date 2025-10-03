import qrcode

img = qrcode.make (input("ingresa dato de qr: "))
img.save("qr.png")
