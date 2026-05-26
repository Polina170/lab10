from PIL import Image 

image=Image.open("otkritka.jpg")
cropped = image.crop((0, 80, 200, 400))
cropped.save("otkritka2.jpg")
cropped.show()