import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# FIGURA (d): Cilindro sólido V: x^2 + y^2 <= 4, 0 <= z <= 3 (Teorema de Gauss)
# =============================================================================
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# 1. Superficie lateral S_lat: r = 2, 0 <= z <= 3
theta = np.linspace(0, 2 * np.pi, 70)
z_lat = np.linspace(0, 3, 30)
TH, ZL = np.meshgrid(theta, z_lat)
XL = 2 * np.cos(TH)
YL = 2 * np.sin(TH)

ax.plot_surface(XL, YL, ZL, color='skyblue', alpha=0.35, edgecolor='none')

# 2. Tapa superior (z = 3) y Base inferior (z = 0)
r_cap = np.linspace(0, 2, 25)
RC, TC = np.meshgrid(r_cap, theta)
XC = RC * np.cos(TC)
YC = RC * np.sin(TC)

ax.plot_surface(XC, YC, np.full_like(XC, 3.0), color='coral', alpha=0.45, edgecolor='none')
ax.plot_surface(XC, YC, np.zeros_like(XC), color='lightgreen', alpha=0.45, edgecolor='none')

# Contornos de tapa y base para nitidez
t_line = np.linspace(0, 2 * np.pi, 200)
ax.plot(2*np.cos(t_line), 2*np.sin(t_line), np.full_like(t_line, 3.0), color='firebrick', lw=2)
ax.plot(2*np.cos(t_line), 2*np.sin(t_line), np.zeros_like(t_line), color='forestgreen', lw=2)

# 3. Normales exteriores en las 3 superficies
# 3a. Normal lateral n_lat = (cos t, sin t, 0)
t_n = np.linspace(0, 2 * np.pi, 8, endpoint=False)
z_n = np.array([1.0, 2.0])
TN, ZN = np.meshgrid(t_n, z_n)
ax.quiver(2*np.cos(TN), 2*np.sin(TN), ZN,
          np.cos(TN), np.sin(TN), np.zeros_like(TN),
          length=0.75, color='navy', linewidth=1.8, arrow_length_ratio=0.3,
          label=r'$\mathbf{n}_{\mathrm{lat}} = (\cos\theta,\sin\theta,0)$ ($\Phi=0$)')

# 3b. Normal tapa superior n_tapa = (0, 0, 1)
r_pt = np.array([0.8, 1.5])
t_pt = np.linspace(0, 2*np.pi, 4, endpoint=False) + np.pi/4
RP, TP = np.meshgrid(r_pt, t_pt)
ax.quiver(RP*np.cos(TP), RP*np.sin(TP), np.full_like(RP, 3.0),
          0, 0, 1, length=0.85, color='firebrick', linewidth=2.2, arrow_length_ratio=0.3,
          label=r'$\mathbf{n}_{\mathrm{tapa}} = (0,0,1)$ ($\Phi=12\pi$)')

# 3c. Normal base inferior n_base = (0, 0, -1)
ax.quiver(RP*np.cos(TP), RP*np.sin(TP), np.zeros_like(RP),
          0, 0, -1, length=0.85, color='forestgreen', linewidth=2.2, arrow_length_ratio=0.3,
          label=r'$\mathbf{n}_{\mathrm{base}} = (0,0,-1)$ ($\Phi=0$)')

# 4. Vectores del campo F sobre la tapa superior (mostrando salida de flujo)
ax.quiver(RP*np.cos(TP), RP*np.sin(TP), np.full_like(RP, 3.0),
          -RP*np.sin(TP), RP*np.cos(TP), np.full_like(RP, 3.0),
          length=0.32, color='darkorange', linewidth=1.6, arrow_length_ratio=0.25,
          label=r'Campo $\mathbf{F}(-y,x,3)$ en la tapa')

# Configuración estética
ax.set_title(r'Figura (d): Cilindro sólido $V$, superficies frontera y normales exteriores (Gauss)',
             fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel('Eje X')
ax.set_ylabel('Eje Y')
ax.set_zlabel('Eje Z')
ax.set_xlim([-3.2, 3.2])
ax.set_ylim([-3.2, 3.2])
ax.set_zlim([-1.2, 4.5])
ax.view_init(elev=20, azim=35)
ax.legend(loc='upper left', fontsize=8.5)
plt.tight_layout()
plt.savefig('figura_d_cilindro_gauss.png', dpi=300)
plt.show()