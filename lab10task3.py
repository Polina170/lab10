from PIL import Image, ImageDraw, ImageFont
cards = {"день рождения": "1.jpg", "новый год": "2.jpg"}
holiday = input("какой праздник? ")
name = input("Введите имя: ")   
img = Image.open(cards[holiday])
draw = ImageDraw.Draw(img)   
text = name + ", поздравляю!"  
font = ImageFont.truetype("arialbd.ttf", 55)
draw.text((50, 30), text, font=font, fill=(255, 0, 0))
final = f"final_{name}.png"  
img.save(final)
img.show()