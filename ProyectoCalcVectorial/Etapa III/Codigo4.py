import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# FIGURA (c): Paraboloide S: z = 4 - x^2 - y^2, x^2 + y^2 <= 4 (Teorema de Stokes)
# =============================================================================
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 1. Parametrización del paraboloide S
rho = np.linspace(0, 2, 50)
theta = np.linspace(0, 2 * np.pi, 70)
RHO, THETA = np.meshgrid(rho, theta)

X = RHO * np.cos(THETA)
Y = RHO * np.sin(THETA)
Z = 4 - RHO**2

surf = ax.plot_surface(X, Y, Z, cmap='coolwarm', alpha=0.72,
                       edgecolor='none', antialiased=True)
cbar = fig.colorbar(surf, ax=ax, shrink=0.6, aspect=15, pad=0.08)
cbar.set_label('Altura $z = 4 - x^2 - y^2$', fontsize=10)

# 2. Frontera C en z = 0 con orientación antihoraria compatible
t = np.linspace(0, 2 * np.pi, 250)
ax.plot(2 * np.cos(t), 2 * np.sin(t), np.zeros_like(t),
        color='black', linewidth=3.0, label=r'Frontera $C=\partial S$ ($z=0$)')

t_arr = np.linspace(0, 2 * np.pi, 8, endpoint=False)
ax.quiver(2*np.cos(t_arr), 2*np.sin(t_arr), np.zeros_like(t_arr),
          -np.sin(t_arr), np.cos(t_arr), np.zeros_like(t_arr),
          length=0.6, color='black', linewidth=2.2, arrow_length_ratio=0.35)

# 3. Vectores normales orientados hacia arriba: N = r_rho x r_theta = (2*rho^2 cos t, 2*rho^2 sin t, rho)
rho_n = np.array([0.6, 1.3, 1.85])
theta_n = np.linspace(0, 2 * np.pi, 8, endpoint=False)
RN, TN = np.meshgrid(rho_n, theta_n)

XN = RN * np.cos(TN)
YN = RN * np.sin(TN)
ZN = 4 - RN**2

Nx = 2 * RN**2 * np.cos(TN)
Ny = 2 * RN**2 * np.sin(TN)
Nz = RN

# Normalizar para graficar dirección unitaria con claridad
norma = np.sqrt(Nx**2 + Ny**2 + Nz**2)
ax.quiver(XN, YN, ZN, Nx/norma, Ny/norma, Nz/norma,
          length=0.65, color='darkgreen', linewidth=1.8, arrow_length_ratio=0.3,
          label=r'Normal unitaria $\mathbf{n}$ (hacia $+z$)')

# 4. Vector rotacional constante rot(F) = (0, 0, 2) en el vértice
ax.quiver(0, 0, 4, 0, 0, 1.2, color='purple', linewidth=3.0,
          arrow_length_ratio=0.25, label=r'$\nabla \times \mathbf{F} = (0,0,2)$')

# Configuración estética
ax.set_title(r'Figura (c): Paraboloide $S$ con normal hacia arriba y frontera $C$ (Stokes)',
             fontsize=12.5, fontweight='bold', pad=15)
ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Y')
ax.set_zlabel('Eje Z')
ax.set_xlim([-2.8, 2.8])
ax.set_ylim([-2.8, 2.8])
ax.set_zlim([0, 5.5])
ax.view_init(elev=22, azim=40)
ax.legend(loc='upper left', fontsize=9)
plt.tight_layout()
plt.savefig('figura_c_paraboloide_stokes.png', dpi=300)
plt.show()