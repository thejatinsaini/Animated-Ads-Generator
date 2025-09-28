import streamlit as st
import os
import sys
from pathlib import Path

# Import local generator
sys.path.append(os.path.dirname(__file__))
from animated_ad_generator import generate_ad

# ---------- PAGE SETTINGS ----------
st.set_page_config(page_title="Animated Ad Generator", page_icon="🎬", layout="wide")
st.title("🎬 Animated Ad Generator")
st.write("Generate beautiful ads with your own text, logo, and background music!")

# ---------- INPUTS IN SIDEBAR ----------
st.sidebar.header("✏️ Customize Your Ad")

name = st.sidebar.text_input("Business Name", "Cafe Mocha")
offer = st.sidebar.text_input("Offer", "Buy 1 Get 1 Free on Cold Brew")
audience = st.sidebar.text_input("Audience", "college students")
vibe = st.sidebar.text_input("Vibe", "fun and energetic")
cta = st.sidebar.text_input("CTA", "Visit today!")
bullets = st.sidebar.text_area("Bullets (comma separated)", "fast wifi,fresh beans,cozy corners")

logo = st.sidebar.file_uploader("Upload Logo (PNG)", type=["png"])
music = st.sidebar.file_uploader("Upload Music (MP3)", type=["mp3"])
palette = st.sidebar.text_input("Palette (comma separated hex)", "#0ea5e9,#1d4ed8")

# ---------- OUTPUT FOLDER ----------
out_dir = Path("out")
out_dir.mkdir(exist_ok=True)
out_gif = out_dir / "ad.gif"
out_mp4 = out_dir / "ad.mp4"

# ---------- GENERATE BUTTON ----------
if st.sidebar.button("🚀 Generate Ad"):
    # Save logo if uploaded
    logo_path = None
    if logo:
        logo_path = out_dir / logo.name
        with open(logo_path, "wb") as f:
            f.write(logo.getbuffer())

    # Save music if uploaded
    music_path = None
    if music:
        music_path = out_dir / music.name
        with open(music_path, "wb") as f:
            f.write(music.getbuffer())

    # Convert inputs
    bullets_list = [b.strip() for b in bullets.split(",") if b.strip()]
    palette_list = [p.strip() for p in palette.split(",") if p.strip()]

    # Call generator
    generate_ad(
        name, offer, audience, vibe,
        bullets_list, cta,
        str(logo_path) if logo_path else None,
        palette_list,
        str(out_gif), str(out_mp4),
        str(music_path) if music_path else None
    )

    # Show success + outputs
    st.success("✅ Ad Generated Successfully!")
    st.image(str(out_gif), caption="Your Animated Ad", use_container_width=True)

    # Download buttons
    with open(out_gif, "rb") as f:
        st.download_button("⬇️ Download GIF", f, file_name="ad.gif", mime="image/gif")

    if out_mp4.exists():
        with open(out_mp4, "rb") as f:
            st.download_button("⬇️ Download MP4", f, file_name="ad.mp4", mime="video/mp4")
else:
    st.info("👈 Fill details in the sidebar and click **Generate Ad** to get started!")
