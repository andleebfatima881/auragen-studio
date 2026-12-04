"""ArtMath Studio: an interactive math art dashboard built with Streamlit, NumPy and Matplotlib."""
import io
import random

import matplotlib.pyplot as plt
import streamlit as st

from art_engine import PALETTES, STYLES, make_figure

st.set_page_config(page_title="ArtMath Studio", page_icon="🎨", layout="wide")

DEFAULTS = {"style": "Harmonic Mandala", "palette": "Vibrant Sunset", "symmetry": 12,
            "layers": 25, "stroke": 1.0, "opacity": 0.8, "seed": 42, "background": "Dark"}
for key, value in DEFAULTS.items():
    st.session_state.setdefault(key, value)


def surprise_me():
    """Pick random settings (runs before the page redraws)."""
    st.session_state.style = random.choice(STYLES)
    st.session_state.palette = random.choice(list(PALETTES))
    st.session_state.symmetry = random.randint(4, 24)
    st.session_state.layers = random.randint(10, 50)
    st.session_state.stroke = round(random.uniform(0.4, 2.0), 1)
    st.session_state.opacity = round(random.uniform(0.4, 1.0), 1)
    st.session_state.seed = random.randint(0, 9999)


st.title("🎨 ArtMath Studio")
st.caption("Explore algorithmic art made from math curves, using Python, NumPy, Matplotlib and Streamlit.")

with st.sidebar:
    st.header("Controls")
    st.button("✨ Surprise me", on_click=surprise_me, use_container_width=True)
    st.selectbox("Art style", STYLES, key="style")
    st.selectbox("Color palette", list(PALETTES), key="palette")
    st.slider("Symmetry order", 3, 24, key="symmetry")
    st.slider("Curve layers", 1, 60, key="layers")
    st.slider("Stroke thickness", 0.2, 3.0, step=0.1, key="stroke")
    st.slider("Opacity", 0.1, 1.0, step=0.1, key="opacity")
    st.number_input("Random seed", 0, 99999, key="seed")
    st.radio("Background", ["Dark", "Light"], key="background", horizontal=True)
    transparent = st.checkbox("Transparent background in the PNG download", value=True)

s = st.session_state
left, right = st.columns([3, 1])

with left:
    fig = make_figure(s.style, s.layers, s.symmetry, s.stroke, s.opacity, s.palette, s.seed, s.background)
    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("Artwork inspector")
    st.metric("Symmetry order", f"{s.symmetry}x")
    st.metric("Total curves", s.layers)
    st.write(f"**Style:** {s.style}")
    st.write(f"**Palette:** {s.palette}")
    st.write(f"**Seed:** {s.seed}")
    st.caption("Same seed and settings always give the same artwork.")

    export_fig = make_figure(s.style, s.layers, s.symmetry, s.stroke, s.opacity, s.palette, s.seed,
                             "Transparent" if transparent else s.background, size=8.0)
    buffer = io.BytesIO()
    export_fig.savefig(buffer, format="png", dpi=200, transparent=transparent)
    plt.close(export_fig)
    st.download_button("⬇ Download PNG", buffer.getvalue(), file_name="artmath.png",
                       mime="image/png", use_container_width=True)