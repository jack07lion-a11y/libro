"""exact number of frames of every piece, from the cue sheet, so the picture never slides against the sound"""
import json, os
c = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../audio/cues.json')); T = c['shots']; I = list(T); r = lambda t: int(round(t * 24)); E = [r(T[k]) for k in I] + [r(T['s29'] + c['title'])]
N = {k: E[i + 1] - E[i] for i, k in enumerate(I)}; N['title'] = r(c['end']) - E[-1]; HEAD = E[0]; TOTAL = r(c['end'])
