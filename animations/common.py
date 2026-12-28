"""Socle des clips : palette, textes, et découpage en étapes pilotées par les clics."""

import json
from pathlib import Path

from manim import DOWN, MathTypst, Scene, Typst, VGroup, config

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path(__file__).resolve().parent / "fonts"
GRAPH = json.loads((ROOT / "data" / "graph.json").read_text())

# Les mêmes valeurs que dans styles/index.css. Une couleur de joueur ne sert qu'à ce joueur.
DESPOTE, TRIBUN, PEUPLE = "#ff9152", "#62b0ff", "#63d8a6"
# TROUBLE signale ce qui coince : oscillation, cycle.
INK, MUTED, FAINT, TROUBLE = "#eef1f6", "#a3aec1", "#55627d", "#f4c752"

# Le fond est noir : le site superpose la vidéo en mode « screen », où le noir est transparent.
config.background_color = "#000000"
config.pixel_width, config.pixel_height = 1920, 900
config.frame_width, config.frame_height = 14.4, 6.75
config.frame_rate = 60


def text(content, size=30, color=INK, weight=400):
    preamble = f'#set text(font: "Atkinson Hyperlegible Next", weight: {weight}, lang: "fr")'
    return Typst(content, font_size=size, color=color, typst_preamble=preamble, font_paths=[str(FONTS)])


def math(content, size=36, color=INK):
    return MathTypst(content, font_size=size, color=color)


def stacked(*mobjects, gap=0.12):
    return VGroup(*mobjects).arrange(DOWN, buff=gap)


class Clip(Scene):
    """Une scène découpée en étapes.

    `step()` marque un arrêt au milieu d'une image fixe : le lecteur du site peut s'y arrêter avec
    quelques images de retard sans que cela se voie.
    """

    HOLD = 0.4

    def setup(self):
        self.cues = []

    def step(self):
        self.wait(self.HOLD)
        self.cues.append(round(self.renderer.time, 3))
        self.wait(self.HOLD)
