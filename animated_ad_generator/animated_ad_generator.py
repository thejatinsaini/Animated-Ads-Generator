from PIL import Image, ImageDraw, ImageFont
import os

try:
    from moviepy.editor import ImageSequenceClip, AudioFileClip
    MOVIEPY_AVAILABLE = True
except:
    MOVIEPY_AVAILABLE = False

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)

def draw_centered_text(draw, text, center, font, fill=(255,255,255), max_width=None, spacing=4):
    import textwrap
    if max_width:
        wrapper = textwrap.TextWrapper(width=max(10, max_width // max(font.size//2,1)))
        lines = wrapper.wrap(text)
        text = "\n".join(lines)
    bbox = draw.multiline_textbbox((0,0), text, font=font, spacing=spacing)
    w, h = bbox[2]-bbox[0], bbox[3]-bbox[1]
    x = center[0] - w//2
    y = center[1] - h//2
    draw.multiline_text((x,y), text, font=font, fill=fill, spacing=spacing, align="center")

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2],16) for i in (0,2,4))

def generate_ad(
    name, offer, audience="", vibe="", bullets=[], cta=None,
    logo_path=None, palette=["#0ea5e9","#1d4ed8"],
    output_gif="out/ad.gif", output_mp4=None, music_path=None
):
    size = (720, 1280)
    bg_color1 = hex_to_rgb(palette[0])
    bg_color2 = hex_to_rgb(palette[1])

    # Gradient background
    img = Image.new("RGB", size, bg_color1)
    for y in range(size[1]):
        ratio = y/size[1]
        r = int(bg_color1[0]*(1-ratio) + bg_color2[0]*ratio)
        g = int(bg_color1[1]*(1-ratio) + bg_color2[1]*ratio)
        b = int(bg_color1[2]*(1-ratio) + bg_color2[2]*ratio)
        for x in range(size[0]):
            img.putpixel((x,y),(r,g,b))

    draw = ImageDraw.Draw(img)
    try:
        title_font = ImageFont.truetype("arial.ttf", 60)
        offer_font = ImageFont.truetype("arial.ttf", 50)
        bullet_font = ImageFont.truetype("arial.ttf", 40)
        small_font = ImageFont.truetype("arial.ttf", 35)
        cta_font = ImageFont.truetype("arial.ttf", 55)
    except:
        # fallback font if arial not found
        title_font = offer_font = bullet_font = small_font = cta_font = ImageFont.load_default()

    draw_centered_text(draw, name, (size[0]//2, 200), title_font)
    draw_centered_text(draw, offer, (size[0]//2, 350), offer_font)
    if audience:
        draw_centered_text(draw, f"For {audience}", (size[0]//2, 450), small_font)
    if vibe:
        draw_centered_text(draw, f"Vibe: {vibe}", (size[0]//2, 500), small_font)

    y = 600
    for bullet in bullets:
        draw_centered_text(draw, f"• {bullet}", (size[0]//2, y), bullet_font)
        y += 60

    if cta:
        draw_centered_text(draw, cta, (size[0]//2, size[1]-200), cta_font)

    if logo_path and os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        logo.thumbnail((150,150))
        img.paste(logo, (size[0]-logo.width-50, 50), logo)

    ensure_dir(os.path.dirname(output_gif))
    img.save(output_gif, format="GIF")
    print(f"GIF generated: {output_gif}")

    if output_mp4 and MOVIEPY_AVAILABLE:
        clip = ImageSequenceClip([img.copy()], fps=1)
        if music_path and os.path.exists(music_path):
            audio = AudioFileClip(music_path)
            clip = clip.set_audio(audio)
        ensure_dir(os.path.dirname(output_mp4))
        clip.write_videofile(output_mp4, codec="libx264")
        print(f"MP4 generated: {output_mp4}")
