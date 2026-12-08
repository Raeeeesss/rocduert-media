"""Shared helpers. Every step is run as:  python3 NAME.py WORKDIR
WORKDIR contains: storyboard.json, voice.mp3, raw/<clip files>.mp4 ; outputs go to WORKDIR/build/."""
import json, os, sys, subprocess
WORK = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
SB = json.load(open(os.path.join(WORK, "storyboard.json"), encoding="utf-8"))
B = os.path.join(WORK, "build"); os.makedirs(B, exist_ok=True)
def bp(*a): return os.path.join(B, *a)
def wp(*a): return os.path.join(WORK, *a)
SANS = "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"   # Malayalam capable; shaped by PIL raqm
LAT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NAVY = (8, 20, 42); YELLOW = (255, 200, 40); TEAL = (46, 230, 200); WHITE = (255, 255, 255)
W, H, FPS = 1080, 1920, 24
def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).decode())
def timeline():
    return json.load(open(bp("timeline.json")))
