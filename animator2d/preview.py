"""Contact sheet of stills at given times: python3 -m animator2d.preview film.py out.png t1 t2 ..."""
import importlib.util, sys
import skia
from .core import W, H
from .render import render_frame
from .core import FPS


def load(path):
    spec = importlib.util.spec_from_file_location("film", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def sheet(film, times, out, cols=6, sc=0.25):
    rows = (len(times) + cols - 1) // cols
    big = skia.Surface(int(W * sc * cols), int(H * sc * rows))
    bc = big.getCanvas()
    bc.clear(skia.ColorBLACK)
    for i, T in enumerate(times):
        img = render_frame(film, int(round(T * FPS))).makeImageSnapshot()
        x, y = (i % cols) * W * sc, (i // cols) * H * sc
        bc.drawImageRect(img, skia.Rect(x, y, x + W * sc, y + H * sc), skia.SamplingOptions(skia.FilterMode.kLinear))
    big.makeImageSnapshot().save(out, skia.kPNG)


if __name__ == "__main__":
    film = load(sys.argv[1])
    ts = [float(x) for x in sys.argv[3:]] or [(s["t0"] + min(s["t1"], film.DURATION)) / 2 for s in film.SHOTS]
    sheet(film, ts, sys.argv[2])
