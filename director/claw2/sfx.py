"""Mêmes bruitages que claw/sfx.py (le moteur est partagé)."""
import os, runpy
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'claw', 'sfx.py'))
