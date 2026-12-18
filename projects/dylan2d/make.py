"""Build « Dylan le faux milliardaire »: python3 projects/dylan2d/make.py [--audio-only]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from animator2d.build import build

build(HERE, "dylan_faux_milliardaire_tiktok.mp4", music_on=False, sfx_db=-8, audio_only="--audio-only" in sys.argv)
