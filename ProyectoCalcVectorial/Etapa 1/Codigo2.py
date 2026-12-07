import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# FIGURA (a): Circunferencia C, campo vectorial F(x,y,z) = (-y, x, z) en 3D
# =============================================================================
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 1. Malla 3D para el campo vectorial F(x, y, z) = (-y, x, z)
x = np.linspace(-2.5, 2.5, 5)
y = np.linspace(-2.5, 2.5, 5)
z = np.linspace(0, 3.5, 4)
X, Y, Z = np.meshgrid(x, y, z)

U = -Y
V = X
W = Z

# Graficar campo vectorial general (semitransparente para claridad visual)
ax.quiver(X, Y, Z, U, V, W, length=0.22, normalize=False,
          color='steelblue', alpha=0.45, arrow_length_ratio=0.3,
          label=r'Campo $\mathbf{F}(x,y,z)=(-y,x,z)$')

# 2. Circunferencia C: r(t) = (2 cos t, 2 sin t, 0), 0 <= t <= 2*pi
t = np.linspace(0, 2 * np.pi, 300)
xc = 2 * np.cos(t)
yc = 2 * np.sin(t)
zc = np.zeros_like(t)
ax.plot(xc, yc, zc, color='crimson', linewidth=3.0,
        label=r'Curva $C$: $\mathbf{r}(t)=(2\cos t, 2\sin t, 0)$')

# Flechas de orientación antihoraria sobre C (vectores tangentes r'(t))
t_arrows = np.linspace(0, 2 * np.pi, 8, endpoint=False)
xa = 2 * np.cos(t_arrows)
ya = 2 * np.sin(t_arrows)
za = np.zeros_like(t_arrows)
tx = -2 * np.sin(t_arrows)
ty = 2 * np.cos(t_arrows)
tz = np.zeros_like(t_arrows)

ax.quiver(xa, ya, za, tx, ty, tz, length=0.35, color='darkred',
          linewidth=2.2, arrow_length_ratio=0.4,
          label=r'Orientación antihoraria $\mathbf{r}\'(t)$')

# 3. Tres puntos seleccionados y sus vectores F(P_i)
puntos = {
    'P1(2,0,0)': (2, 0, 0),
    'P2(0,2,1)': (0, 2, 1),
    'P3(-1,-1,3)': (-1, -1, 3)
}
for etiqueta, (px, py, pz) in puntos.items():
    fx, fy, fz = -py, px, pz
    ax.scatter(px, py, pz, color='black', s=65, zorder=5)
    ax.quiver(px, py, pz, fx, fy, fz, length=0.45, color='darkorange',
              linewidth=2.5, arrow_length_ratio=0.3)
    ax.text(px + 0.15, py + 0.15, pz + 0.15, etiqueta,
            fontsize=9, fontweight='bold', color='black')

# Configuración estética
ax.set_title(r'Campo vectorial $\mathbf{F}=(-y,x,z)$ y circunferencia orientada $C$',
             fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Y')
ax.set_zlabel('Eje Z')
ax.set_xlim([-3, 3])
ax.set_ylim([-3, 3])
ax.set_zlim([-0.5, 4])
ax.view_init(elev=25, azim=35)
ax.legend(loc='upper left', fontsize=9)
plt.tight_layout()
plt.savefig('figura_a_circunferencia_campo3D.png', dpi=300)
plt.show()