"""Direction: what happens in every shot, second by second, and how the camera moves. W is the world built by film.py."""
import numpy as np, bpy, json, os
import film as F_, motion as mo, sets, faces, tack, army
from motion import A, TAU, ss, rot, about, sn1, mat, putv, tr
V = mo.SPEED
def rig_cam(W, l, t, lens, focus, roll=0., ride=0., move=lambda t: (0, 0, 0), aim=lambda t: (0, 0, 0), zoom=lambda t: 0., shake=.0, bob=0.):
    """l, t as on the storyboard; ride = follows the horses at their speed; shake = handheld; bob = the car on the rough road"""
    l, t_, f = A(*l), A(*t), A(*focus)
    def c(t):
        d = A(ride * V * (t - W.tm), 0, 0); b = bob * A(0, .5 * sn1(9 * t, 1), sn1(13 * t, 2) + .6 * np.sin(TAU * t / mo.STRIDE)); h = F_.hand(t, shake); return l + d + A(*move(t)) + h + b, t_ + d + A(*aim(t)) + h * .4 + b * .5 + F_.hand(t, shake * .5, 9), lens + zoom(t), roll + shake * .25 * sn1(1.3 * t, 5), f + d
    W.cam = c
def wide(W, half): sets.WIDE[:] = [half, int(half * 2 / .062)]
def s02_pre(W): W.track = V * W.T; W.tm = W.T / 2; wide(W, 17)
def s02(W): rig_cam(W, (3.1, 1.75, .24), (0, -.1, .78), 26, (.6, .15, .3), .07, 1., lambda t: (.25 - .25 * t, 0, .03 * t), shake=.012, bob=.012)
def s04_pre(W): W.track = 0; W.tm = 1.1; wide(W, 24)
def s04(W): rig_cam(W, (20, 1.0, 1.05), (0, -.2, 1.55), 105, (2.2, 0, 1.8), 0, 0., lambda t: (.0, 0, .12 * t), aim=lambda t: (.0, 0, .10 * t), shake=.02)
