from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# Rates (later OCR will update these automatically)
USD_BUY = "4041"
USD_SELL = "4061"

THB_BUY = "121.7"
THB_SELL = "122.2"

# Create board
img = Image.new("RGB", (1200, 900), (150, 0, 0))
draw = ImageDraw.Draw(img)

# Fonts
title_font = ImageFont.truetype("arial.ttf", 50)
text_font = ImageFont.truetype("arial.ttf", 35)

gold = (255, 215, 0)
white = (255, 255, 255)

# Header
draw.text((250, 40), "PHAT PHEANG 68 EXCHANGE", fill=gold, font=title_font)
draw.text((420, 100), "ផាត់ ភាង 68", fill=white, font=text_font)

# Contact
draw.text((50, 180), "☎ 096 333 8811", fill=white, font=text_font)
draw.text((50, 230), "☎ 088 666 8990", fill=white, font=text_font)
draw.text((50, 280), "☎ 070 217 879", fill=white, font=text_font)

draw.text((700, 220), "Telegram: @lenghoor", fill=gold, font=text_font)

# Date
now = datetime.now()
draw.text((50, 350), f"Date: {now:%d/%m/%Y}", fill=white, font=text_font)
draw.text((700, 350), f"Time: {now:%H:%M}", fill=white, font=text_font)

# Table
draw.rectangle((100, 420, 1100, 700), outline=gold, width=3)

draw.text((150, 450), "CUR", fill=gold, font=text_font)
draw.text((500, 450), "BUY", fill=gold, font=text_font)
draw.text((800, 450), "SELL", fill=gold, font=text_font)

# USD
draw.text((150, 520), "USD", fill=white, font=text_font)
draw.text((500, 520), USD_BUY, fill=(0,255,0), font=text_font)
draw.text((800, 520), USD_SELL, fill=(255,255,255), font=text_font)

# THB
draw.text((150, 590), "THB", fill=white, font=text_font)
draw.text((500, 590), THB_BUY, fill=(0,255,0), font=text_font)
draw.text((800, 590), THB_SELL, fill=(255,255,255), font=text_font)

# KHR
draw.text((150, 660), "KHR", fill=white, font=text_font)
draw.text((500, 660), "-", fill=white, font=text_font)
draw.text((800, 660), "-", fill=white, font=text_font)

# Footer
draw.text((180, 780), "អត្រាប្តូរប្រាក់ប្រចាំថ្ងៃ", fill=gold, font=text_font)

img.save("final_board.png")

print("✅ final_board.png created")