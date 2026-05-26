from PIL import Image 

v={"день рождения:" "otkritka.jpg", "новый год:" "ng.jpg"}
print("праздники: новый год/день рождение")
p=input("напишите название праздника")
if p =="день рождения":
    image=Image.open("otkritka.jpg")
    image.show()
elif  p=="новый год":
     image=Image.open("ng.jpg")
     image.show()