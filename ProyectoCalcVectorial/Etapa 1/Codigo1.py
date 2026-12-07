import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# ETAPA I (Punto 1): Campo vectorial F(x,y,z) = (-y, x, z) y puntos evaluados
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

# 2. Tres puntos seleccionados y sus vectores F(P_i)
puntos = {
    'P1(2,0,0)': (2, 0, 0),
    'P2(0,2,1)': (0, 2, 1),
    'P3(-1,-1,3)': (-1, -1, 3)
}

for idx, (etiqueta, (px, py, pz)) in enumerate(puntos.items()):
    fx, fy, fz = -py, px, pz
    ax.scatter(px, py, pz, color='black', s=65, zorder=5)
    
    # Etiqueta en leyenda solo en la primera iteración para no duplicar
    lbl = r'Vectores evaluados $\mathbf{F}(P_i)$' if idx == 0 else None
    ax.quiver(px, py, pz, fx, fy, fz, length=0.45, color='darkorange',
              linewidth=2.5, arrow_length_ratio=0.3, label=lbl)
    
    ax.text(px + 0.15, py + 0.15, pz + 0.15,
            f'{etiqueta}\nF=({fx},{fy},{fz})',
            fontsize=9, fontweight='bold', color='black')

# Configuración estética
ax.set_title(r'Campo vectorial $\mathbf{F}(x,y,z)=(-y,x,z)$ y evaluación en puntos $P_i$',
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
plt.savefig('figura_etapa1_campo3D.png', dpi=300)
plt.show()