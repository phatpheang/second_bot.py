from PIL import Image, ImageDraw, ImageFont

img = Image.open("6053353501879898856.jpg")

draw = ImageDraw.Draw(img)

try:
    font = ImageFont.truetype("arial.ttf", 44)
except:
    font = ImageFont.load_default()

draw.text((600, 390), "4041", fill="green", font=font)
draw.text((820, 390), "4061", fill="red", font=font)

draw.text((600, 500), "121.7", fill="green", font=font)
draw.text((820, 500), "122.2", fill="red", font=font)

img.save("final_board.png")

print("final_board.png created")