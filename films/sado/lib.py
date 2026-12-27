"""Sado models in the shared library format.  python3 lib.py pack | unpack | check     ../../library/Sado_qoshoyoq.lib <-> ../../cache/sado"""
import sys, os; D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(D + '/../../src'); import library as L
L.C = os.path.abspath(D + '/../../cache/sado'); L.GROUPS = {'Sado_qoshoyoq': 'kid_de49499a.npz mom_4f9b03b6.npz'}
if __name__ == '__main__': os.makedirs(L.C, exist_ok=True); a = sys.argv[1]; print(L.unpack('Sado_qoshoyoq', L.C) if a == 'unpack' else getattr(L, a)('Sado_qoshoyoq'))
