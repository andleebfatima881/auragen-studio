"""Drawing engine for ArtMath Studio: turns math curves into art with NumPy and Matplotlib."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

STYLES = ["Harmonic Mandala", "Rose Curves", "Spirograph", "Wave Field"]

PALETTES = {
    "Vibrant Sunset": ["#ff5f6d", "#ffc371", "#ff9a44", "#fc6076", "#ffd452"],
    "Ocean Breeze": ["#00c6ff", "#0072ff", "#00d4aa", "#48dbfb", "#1e90ff"],
    "Neon Night": ["#ff2e93", "#00f5d4", "#9b5de5", "#fee440", "#00bbf9"],
    "Forest Mist": ["#2d6a4f", "#52b788", "#95d5b2", "#b7e4c7", "#74c69d"],
    "Pastel Dream": ["#ffadad", "#ffd6a5", "#fdffb6", "#caffbf", "#9bf6ff", "#bdb2ff"],
    "Monochrome": ["#f8f9fa", "#ced4da", "#adb5bd", "#6c757d", "#343a40"],
}

BACKGROUNDS = {"Dark": "#0b1020", "Light": "#fbfbfd", "Transparent": "none"}


def _color(palette, i):
    colors = PALETTES[palette]
    return colors[i % len(colors)]


def _harmonic_mandala(ax, rng, layers, n, lw, alpha, palette):
    theta = np.linspace(0, 2 * np.pi, 1800)
    for i in range(layers):
        t = (i + 1) / layers
        phase = i * 0.18 + rng.uniform(-0.04, 0.04)   # slow twist from layer to layer
        a = 0.14 + 0.12 * rng.random()
        b = 0.04 + 0.08 * rng.random()
        r = t * (1 + a * np.cos(n * theta + phase) + b * np.cos(2 * n * theta + 2 * phase))
        ax.plot(r * np.cos(theta), r * np.sin(theta), color=_color(palette, i), lw=lw, alpha=alpha)


def _rose_curves(ax, rng, layers, n, lw, alpha, palette):
    theta = np.linspace(0, 12 * np.pi, 6000)
    for i in range(layers):
        k = n * (1 + 0.06 * i) / 2
        scale = 1 - 0.8 * i / max(layers, 1)
        r = scale * np.cos(k * theta + rng.uniform(0, 0.5))
        ax.plot(r * np.cos(theta), r * np.sin(theta), color=_color(palette, i), lw=lw, alpha=alpha)


def _spirograph(ax, rng, layers, n, lw, alpha, palette):
    t = np.linspace(0, 2 * np.pi * 30, 9000)
    big_r, small_r = float(n + 2), 3.0
    for i in range(layers):
        d = small_r * (0.5 + 1.5 * (i + 1) / layers)
        x = (big_r - small_r) * np.cos(t) + d * np.cos((big_r - small_r) / small_r * t)
        y = (big_r - small_r) * np.sin(t) - d * np.sin((big_r - small_r) / small_r * t)
        s = 1 / (big_r + 2)
        ax.plot(x * s, y * s, color=_color(palette, i), lw=lw, alpha=alpha)


def _wave_field(ax, rng, layers, n, lw, alpha, palette):
    x = np.linspace(-1, 1, 1500)
    f1, f2 = n / 2, n * 0.7
    p1, p2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    for i in range(layers):
        y0 = -1 + 2 * i / max(layers - 1, 1)
        envelope = np.exp(-3 * y0 ** 2) * 0.35 + 0.03
        y = y0 + envelope * (np.sin(f1 * np.pi * x + p1 + 3 * y0) + 0.5 * np.sin(f2 * np.pi * x + p2 - 2 * y0))
        ax.plot(x, y, color=_color(palette, i), lw=lw, alpha=alpha)


_DRAWERS = {
    "Harmonic Mandala": _harmonic_mandala,
    "Rose Curves": _rose_curves,
    "Spirograph": _spirograph,
    "Wave Field": _wave_field,
}


def make_figure(style="Harmonic Mandala", layers=25, symmetry=12, stroke=1.0, opacity=0.8,
                palette="Vibrant Sunset", seed=42, background="Dark", size=7.0):
    """Return a Matplotlib figure with the chosen artwork."""
    rng = np.random.default_rng(int(seed))
    fig, ax = plt.subplots(figsize=(size, size))
    bg = BACKGROUNDS[background]
    if bg == "none":
        fig.patch.set_alpha(0)
        ax.patch.set_alpha(0)
    else:
        fig.patch.set_facecolor(bg)
        ax.set_facecolor(bg)
    _DRAWERS[style](ax, rng, int(layers), int(symmetry), float(stroke), float(opacity), palette)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.margins(0.05)
    fig.subplots_adjust(0, 0, 1, 1)
    return fig