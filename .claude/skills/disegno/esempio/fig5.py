# Ciclo della stima MA (FIR tipo 1), versione essenziale. N = ordine
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path
B, V = '#1f5fa8', '#2f7d4f'
fig, ax = plt.subplots(figsize=(10, 7), layout='constrained')
RR, r = 2.6, 1.0
P = lambda d: np.array([RR*np.cos(np.radians(d)), RR*np.sin(np.radians(d))])
def arr(p, q, c, rad=0):
    ax.annotate('', q, p, arrowprops=dict(arrowstyle='-|>', color=c, lw=3, mutation_scale=28, shrinkA=0, shrinkB=0, connectionstyle=f'arc3,rad={rad}'))
def nodo(p, t, c, fc, fs=21):
    ax.add_patch(Circle(p, r, fc=fc, ec=c, lw=3, zorder=3)); ax.text(*p, t, ha='center', va='center', fontsize=fs, zorder=4)
for d, t in ((90, '$\\hat{r}_{xx}[N-l]$'), (-30, '$h[l]$'), (210, '$l+1$')): nodo(P(d), t, B, '#eef4fb')
g = 25                                   # semi-angolo occupato da un nodo, con margine
for d in (90, -30, 210): arr(P(d-g), P(d-120+g), B, -.19)
nodo((-5.2, 2.6), '$h[0]$', V, '#eef7f1'); arr((-4.1, 2.6), (-1.1, 2.6), V)
ax.text(-2.6, 2.85, '$l=1$', ha='center', fontsize=17, color=V)
x, y = P(-30); nodo((x+4.2, y), 'PSD', V, '#eef7f1'); arr((x+1.1, y), (x+3.1, y), V)
ax.text(x+2.1, y+.3, '$l=N/2$', ha='center', fontsize=17, color=V)
ax.set(xlim=(-6.5, 7.8), ylim=(-3.1, 3.9), aspect='equal'); ax.axis('off')
fig.savefig(Path(__file__).with_name('fig5.png'), dpi=140)
