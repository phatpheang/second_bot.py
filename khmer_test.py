from PIL import Image, ImageDraw, ImageFont

img = Image.new("RGB", (900, 300), "white")
draw = ImageDraw.Draw(img)

font = ImageFont.truetype(
    "NotoSansKhmer-Regular.ttf",
    42
)

draw.text(
    (30, 100),
    "អត្រាប្តូរប្រាក់ប្រចាំថ្ងៃ",
    fill="black",
    font=font
)

img.save("khmer_test.png")

print("✅ khmer_test.png created")