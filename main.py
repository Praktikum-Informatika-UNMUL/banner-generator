import csv
import os
from PIL import Image, ImageDraw, ImageFont
import cairosvg
from io import BytesIO

# path
base_square_bg = "assets/base/base-square.png"
base_classroom_bg = "assets/base/base-classroom.png"
data_path = "class.csv"
output_path = "banners/"

# dimensions for banner
square_size = 1080
classroom_width = 1620
classroom_height = 400

# constants
classes = ["A1","A2", "B1", "B2", "C1", "C2"]
font_path = "assets/fonts/static/Quicksand-Bold.ttf"
title_size = 96
course_title_size = 32
color = "#FFFFFF"

def load_csv_data(csv_path):
    """Load course data from CSV file"""
    courses = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            courses.append(row)
    return courses

def svg_to_png(svg_path, output_size):
    """Convert SVG to PNG with specified size"""
    png_data = cairosvg.svg2png(url=svg_path, output_width=output_size, output_height=output_size)
    return Image.open(BytesIO(png_data))

def wrap_text(text, font, max_width, draw):
    """Wrap text to fit within max_width"""
    words = text.split()
    lines = []
    current_line = []
    
    for word in words:
        test_line = ' '.join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        width = bbox[2] - bbox[0]
        
        if width <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                lines.append(word)
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return lines

def draw_multiline_text(draw, pos, text, font, fill, max_width, align='left'):
    """Draw multi-line text with proper alignment"""
    lines = wrap_text(text, font, max_width, draw)
    x, y = pos
    line_height = font.size + 10
    
    for line in lines:
        if align == 'center':
            bbox = draw.textbbox((0, 0), line, font=font)
            line_width = bbox[2] - bbox[0]
            draw.text((x - line_width // 2, y), line, fill=fill, font=font)
        else:
            draw.text((x, y), line, fill=fill, font=font)
        y += line_height
    
    return len(lines), y

def generate_classroom_banner(course_name, class_code, year, icon_path, output_file):
    """Generate classroom banner (1620x400)"""
    img = Image.open(base_classroom_bg).convert("RGBA")
    draw = ImageDraw.Draw(img)
    
    font_large = ImageFont.truetype(font_path, title_size)
    font_small = ImageFont.truetype(font_path, course_title_size)
    
    year_short = year[-2:] if len(year) == 4 else year
    class_text = f"{class_code} {year_short}"
    draw.text((80, 100), class_text, fill=color, font=font_large)
    
    course_box_x = 80
    course_box_y = 220
    box_padding = 10
    
    bbox = draw.textbbox((course_box_x, course_box_y), course_name, font=font_small)
    draw.rectangle(
        [bbox[0] - box_padding, bbox[1] - box_padding, 
         bbox[2] + box_padding, bbox[3] + box_padding],
        fill=color
    )
    draw.text((course_box_x, course_box_y), course_name, fill="#8B0000", font=font_small)
    
    if os.path.exists(icon_path):
        icon = svg_to_png(icon_path, 200)
        icon_x = classroom_width - 280
        icon_y = (classroom_height - 200) // 2
        img.paste(icon, (icon_x, icon_y), icon)
    
    
    img.save(output_file)
    print(f"Generated: {output_file}")

def generate_square_banner(course_name, class_code, year, icon_path, output_file):
    """Generate square banner for WhatsApp (1080x1080)"""
    img = Image.open(base_square_bg).convert("RGBA")
    draw = ImageDraw.Draw(img)
    
    font_large = ImageFont.truetype(font_path, title_size)
    font_small = ImageFont.truetype(font_path, course_title_size)
    
    if os.path.exists(icon_path):
        icon = svg_to_png(icon_path, 250)
        icon_x = (square_size - 250) // 2
        icon_y = 200
        img.paste(icon, (icon_x, icon_y), icon)
    
    year_short = year[-2:] if len(year) == 4 else year
    class_text = f"{class_code} {year_short}"
    bbox = draw.textbbox((0, 0), class_text, font=font_large)
    text_width = bbox[2] - bbox[0]
    text_x = (square_size - text_width) // 2
    text_y = 500
    draw.text((text_x, text_y), class_text, fill=color, font=font_large)
    
    bbox = draw.textbbox((0, 0), course_name, font=font_small)
    text_width = bbox[2] - bbox[0]
    box_padding = 15
    box_x = (square_size - text_width) // 2 - box_padding
    box_y = 650
    
    draw.rectangle(
        [box_x, box_y, 
         box_x + text_width + box_padding * 2, box_y + 50],
        fill=color
    )
    draw.text((box_x + box_padding, box_y + 5), course_name, fill="#8B0000", font=font_small)
    
    
    img.save(output_file)
    print(f"Generated: {output_file}")

def generate_community_banner(course_name, year, icon_path, output_file):
    """Generate community WhatsApp banner (1080x1080)"""
    img = Image.open(base_square_bg).convert("RGBA")
    draw = ImageDraw.Draw(img)
    
    font_large = ImageFont.truetype(font_path, 72)
    font_year = ImageFont.truetype(font_path, 48)
    
    if os.path.exists(icon_path):
        icon = svg_to_png(icon_path, 250)
        icon_x = (square_size - 250) // 2
        icon_y = 200
        img.paste(icon, (icon_x, icon_y), icon)
    
    max_width = square_size - 100
    lines = wrap_text(course_name, font_large, max_width, draw)
    
    line_height = font_large.size + 10
    total_text_height = len(lines) * line_height
    text_y = 520 - ((len(lines) - 1) * line_height // 2)
    
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font_large)
        text_width = bbox[2] - bbox[0]
        text_x = (square_size - text_width) // 2
        draw.text((text_x, text_y), line, fill=color, font=font_large)
        text_y += line_height
    
    bbox = draw.textbbox((0, 0), year, font=font_year)
    text_width = bbox[2] - bbox[0]
    box_padding = 15
    box_x = (square_size - text_width) // 2 - box_padding
    box_y = 680 + ((len(lines) - 1) * 30)
    
    draw.rectangle(
        [box_x, box_y, 
         box_x + text_width + box_padding * 2, box_y + 60],
        fill=color
    )
    draw.text((box_x + box_padding, box_y + 5), year, fill="#8B0000", font=font_year)
    
    
    img.save(output_file)
    print(f"Generated: {output_file}")

def generate_aslab_banner(course_name, year, icon_path, output_file):
    """Generate Aslab WhatsApp banner (1080x1080)"""
    img = Image.open(base_square_bg).convert("RGBA")
    draw = ImageDraw.Draw(img)
    
    font_large = ImageFont.truetype(font_path, 72)
    font_year = ImageFont.truetype(font_path, 48)
    
    if os.path.exists(icon_path):
        icon = svg_to_png(icon_path, 250)
        icon_x = (square_size - 250) // 2
        icon_y = 180
        img.paste(icon, (icon_x, icon_y), icon)
    
    aslab_text = "Aslab"
    bbox = draw.textbbox((0, 0), aslab_text, font=font_large)
    text_width = bbox[2] - bbox[0]
    text_x = (square_size - text_width) // 2
    text_y = 480
    draw.text((text_x, text_y), aslab_text, fill=color, font=font_large)
    
    max_width = square_size - 100
    lines = wrap_text(course_name, font_large, max_width, draw)
    
    line_height = font_large.size + 10
    text_y = 580
    
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font_large)
        text_width = bbox[2] - bbox[0]
        text_x = (square_size - text_width) // 2
        draw.text((text_x, text_y), line, fill=color, font=font_large)
        text_y += line_height
    
    bbox = draw.textbbox((0, 0), year, font=font_year)
    text_width = bbox[2] - bbox[0]
    box_padding = 15
    box_x = (square_size - text_width) // 2 - box_padding
    box_y = text_y + 20
    
    draw.rectangle(
        [box_x, box_y, 
         box_x + text_width + box_padding * 2, box_y + 60],
        fill=color
    )
    draw.text((box_x + box_padding, box_y + 5), year, fill="#8B0000", font=font_year)
    
    
    img.save(output_file)
    print(f"Generated: {output_file}")

def main():
    """Main function to generate all banners"""
    os.makedirs(output_path, exist_ok=True)
    
    courses = load_csv_data(data_path)
    
    print(f"Generating banners for {len(courses)} courses...")
    
    for course in courses:
        course_name = course['course']
        year = course['year']
        icon_path = course['icon']
        
        safe_name = course_name.replace(' ', '_').replace('/', '_')
        
        course_dir = os.path.join(output_path, safe_name)
        os.makedirs(course_dir, exist_ok=True)
        
        print(f"\nGenerating banners for: {course_name}")
        
        for class_code in classes:
            output_file = os.path.join(course_dir, f"classroom_{class_code}.png")
            generate_classroom_banner(course_name, class_code, year, icon_path, output_file)
        
        for class_code in classes:
            output_file = os.path.join(course_dir, f"wa_{class_code}.png")
            generate_square_banner(course_name, class_code, year, icon_path, output_file)
        
        output_file = os.path.join(course_dir, "community.png")
        generate_community_banner(course_name, year, icon_path, output_file)
        
        output_file = os.path.join(course_dir, "aslab.png")
        generate_aslab_banner(course_name, year, icon_path, output_file)
    
    print(f"\n✓ All banners generated successfully in '{output_path}' directory!")

if __name__ == "__main__":
    main()
