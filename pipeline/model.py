import json
TIM = json.load(open('timing.json'))


def T(i, frac=0.0):
    s, e = TIM[i]['s'], TIM[i]['e']
    return s + (e - s) * frac


def Tend(i):
    return TIM[i]['e']


class A:
    """acteur : fn(closed:bool) -> svg ; animations"""
    def __init__(self, fn, anim='breath', at=None, blink=True, slide=None, sdur=0.6, jump=None, bob=None, rot=None, pop=False, shake=None, fade=None, alpha=1.0, z=0, path=None):
        self.fn, self.anim, self.at, self.blink, self.slide, self.sdur = fn, anim, at, blink, slide, sdur
        self.jump, self.bob, self.rot, self.pop, self.shake, self.fade, self.alpha, self.z, self.path = jump, bob, rot, pop, shake, fade, alpha, z, path


class O:
    """overlay : frag=(svg,w,h) centré, position x,y ; at = secondes relatives au début du plan ou tuple ('s',i,frac)"""
    def __init__(self, frag, x, y, at=0.0, anim='pop', screen=False, sfx='pop', dur=0.35, until=None, glow=False):
        self.frag, self.x, self.y, self.at, self.anim, self.screen, self.sfx, self.dur, self.until, self.glow = frag, x, y, at, anim, screen, sfx, dur, until, glow


class Shot:
    def __init__(self, at, bg, actors=(), ov=(), cam=None, punch=(), shake=(), parts=None, tag=None, vhs=False,
                 fade_in=0.0, fade_out=0.0, flash=(), sfx=(), dark=0.0, kind='scene', card=None, pan=None, nograin=False):
        self.at = at if isinstance(at, tuple) else (at, 0.0)
        self.bg, self.actors, self.ov = bg, list(actors), list(ov)
        self.cam = cam or (1.0, 1.07, 960, 540)
        self.pan = pan  # (fx0,fy0,fx1,fy1)
        self.punch, self.shake, self.parts, self.tag, self.vhs = list(punch), list(shake), parts, tag, vhs
        self.fade_in, self.fade_out, self.flash, self.sfx, self.dark = fade_in, fade_out, list(flash), list(sfx), dark
        self.kind, self.card, self.nograin = kind, card, nograin
