import random
import math
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import io
import time

# ===============================================================
# 🎨 Step 1. Random Color Palette (Pastel Tones)
# ===============================================================
def random_palette(k=6):
    """Generate a soft pastel random color palette."""
    colors = []
    for _ in range(k):
        r = random.uniform(0.5, 1.0)
        g = random.uniform(0.5, 1.0)
        b = random.uniform(0.5, 1.0)
        colors.append((r, g, b))
    return colors


# ===============================================================
# 🌿 Step 2. Organic Blob Generator
# ===============================================================
def blob(center=(0.5, 0.5), r=0.3, points=200, wobble=0.15):
    """Generate an organic blob shape around a center point."""
    angles = np.linspace(0, 2 * math.pi, points)
    radii = r * (1 + wobble * (np.random.rand(points) - 0.5))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y


# ===============================================================
# 🖼 Step 3. Main Draw Function
# ===============================================================
def draw_poster():
    """Render a generative abstract poster."""
    seed = int(time.time() * 1000) % (2**32 - 1)
    random.seed(seed)
    np.random.seed(seed)

    n_layers = random.randint(6, 12)
    wobble = random.uniform(0.05, 0.3)

    fig, ax = plt.subplots(figsize=(7, 10))
    ax.axis("off")
    ax.set_facecolor((0.98, 0.98, 0.97))

    palette = random_palette(6)

    for i in range(n_layers):
        cx, cy = random.random(), random.random()
        rr = random.uniform(0.15, 0.45)
        x, y = blob(center=(cx, cy), r=rr, wobble=wobble)
        color = random.choice(palette)
        alpha = random.uniform(0.25, 0.6)
        ax.fill(x, y, color=color, alpha=alpha, edgecolor=(0, 0, 0, 0))

    # Text labels
    ax.text(0.05, 0.95, "Generative Poster", fontsize=18, weight="bold", transform=ax.transAxes)
    ax.text(0.05, 0.91, "Arts & Advanced Big Data", fontsize=11, transform=ax.transAxes)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    return fig


# ===============================================================
# 🌐 Step 4. Streamlit UI
# ===============================================================
st.set_page_config(page_title="🎨 Generative Poster", layout="centered")
st.title("🎨 Generative Abstract Poster")
st.markdown("Click the button below to generate a new unique poster each time.")

# Button to regenerate
if st.button("🎲 Generate Random Poster"):
    fig = draw_poster()
    st.pyplot(fig)
else:
    fig = draw_poster()
    st.pyplot(fig)

# Download button
png_bytes = io.BytesIO()
fig.savefig(png_bytes, format="png", dpi=300, bbox_inches="tight")
st.download_button(
    "💾 Download Poster as PNG",
    data=png_bytes.getvalue(),
    file_name="poster.png",
    mime="image/png"
)

st.markdown("---")
st.caption("Developed by Arts & Advanced Big Data • Minimal Random Edition")
