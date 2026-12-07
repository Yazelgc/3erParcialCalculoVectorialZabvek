import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# =============================================================================
# FIGURA (b): Disco D: x^2 + y^2 <= 4, z = 0 (Teorema de Green)
# =============================================================================
fig, ax = plt.subplots(figsize=(8, 8))

# 1. Sombrear el disco D
disco = Circle((0, 0), radius=2.0, facecolor='lightblue', alpha=0.45,
               edgecolor='crimson', linewidth=2.8, zorder=2,
               label=r'Disco $D$: $x^2 + y^2 \leq 4,\; z=0$')
ax.add_patch(disco)

# 2. Campo vectorial 2D en z=0: F(x, y, 0) = (-y, x)
x = np.linspace(-2.6, 2.6, 17)
y = np.linspace(-2.6, 2.6, 17)
X, Y = np.meshgrid(x, y)
P = -Y
Q = X
magnitud = np.hypot(P, Q)

# Graficar vectores con mapa de color según magnitud
quiv = ax.quiver(X, Y, P, Q, magnitud, cmap='viridis', scale=32,
                 width=0.0045, zorder=3)
cbar = plt.colorbar(quiv, ax=ax, fraction=0.046, pad=0.04)
cbar.set_label(r'Magnitud $\|\mathbf{F}(x,y,0)\| = \sqrt{x^2+y^2}$', fontsize=10)

# 3. Flechas de orientación antihoraria sobre la frontera C = dD
angulos = np.linspace(0, 2 * np.pi, 8, endpoint=False)
xc = 2 * np.cos(angulos)
yc = 2 * np.sin(angulos)
tx = -np.sin(angulos)
ty = np.cos(angulos)

ax.quiver(xc, yc, tx, ty, color='darkred', scale=12, width=0.009,
          headwidth=4.5, zorder=4, label=r'Frontera $C=\partial D$ (antihorario)')

# 4. Anotación del rotacional escalar (Teorema de Green)
ax.text(0, 0, r'$\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 2$'
              '\n'
              r'$\iint_D 2\,dA = 8\pi$',
        ha='center', va='center', fontsize=11, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='white', edgecolor='navy', alpha=0.9),
        zorder=5)

# Configuración de ejes
ax.axhline(0, color='gray', linewidth=0.8, linestyle='--')
ax.axvline(0, color='gray', linewidth=0.8, linestyle='--')
ax.set_aspect('equal')
ax.set_xlim([-2.8, 2.8])
ax.set_ylim([-2.8, 2.8])
ax.set_title(r'Figura (b): Región $D$, frontera orientada $C$ y campo $(P,Q)=(-y,x)$ en $z=0$',
             fontsize=12, fontweight='bold', pad=12)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.legend(loc='upper right', fontsize=9)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
plt.savefig('figura_b_disco_green.png', dpi=300)
plt.show()