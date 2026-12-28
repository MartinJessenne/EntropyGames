"""Rend les clips et tout ce dont le site a besoin pour les jouer clic par clic.

    uv run python render.py                    tous les clips, en qualité finale
    uv run python render.py Mots --quick       un seul, en brouillon

Pour chaque clip : public/videos/<nom>.webm, une image fixe par arrêt (<nom>-<i>.png, pour le PDF
et la vue d'ensemble), et les instants des arrêts dans data/clips.json.
"""

import argparse
import json
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor

import clips
from common import ROOT
from manim import tempconfig

VIDEOS = ROOT / "public" / "videos"
INDEX = ROOT / "data" / "clips.json"


def ffmpeg(*arguments):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, arguments)], check=True)


def render(name, quick):
    slug = name.lower()
    with tempfile.TemporaryDirectory() as media:
        options = {"media_dir": media, "disable_caching": True, "progress_bar": "none", "verbosity": "ERROR",
                   "output_file": slug}
        if quick:
            options |= {"pixel_width": 960, "pixel_height": 450, "frame_rate": 15}
        with tempconfig(options):
            scene = getattr(clips, name)()
            scene.render()
            movie = scene.renderer.file_writer.movie_file_path
        # Une image clé toutes les 30 images : revenir à un arrêt est immédiat.
        ffmpeg("-i", movie, "-c:v", "libvpx-vp9", "-crf", 30, "-b:v", 0, "-g", 30, "-row-mt", 1,
               "-cpu-used", 4, "-pix_fmt", "yuv420p", "-an", VIDEOS / f"{slug}.webm")
        for old in VIDEOS.glob(f"{slug}-*.png"):
            old.unlink()
        for i, cue in enumerate(scene.cues):
            ffmpeg("-ss", cue, "-i", movie, "-frames:v", 1, VIDEOS / f"{slug}-{i}.png")
    return slug, scene.cues


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="*", default=[c.__name__ for c in clips.CLIPS])
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    VIDEOS.mkdir(parents=True, exist_ok=True)
    index = json.loads(INDEX.read_text()) if INDEX.exists() else {}
    with ProcessPoolExecutor(max_workers=4) as pool:
        for slug, cues in pool.map(render, args.names, [args.quick] * len(args.names)):
            index[slug] = cues
            print(slug, cues)
    INDEX.write_text(json.dumps(index, indent=2) + "\n")
