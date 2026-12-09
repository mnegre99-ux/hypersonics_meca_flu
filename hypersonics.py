import numpy as np
import matplotlib.pyplot as plt

# --- Conditions amont (énoncé) ---
M_inf   = 5.0              # cas à traiter : 5.0 puis 30.0
p_inf   = 1e-3 * 101325.0  # Pa  (1e-3 atm)
T_inf   = 300.0            # K
gamma   = 1.4              # gaz parfait (hypothèse à justifier, surtout à M = 30)
R_air   = 287.0            # J/(kg.K)

# --- Grandeurs amont dérivées ---
rho_inf = p_inf / (R_air * T_inf)            # kg/m^3
c_inf   = np.sqrt(gamma * R_air * T_inf)     # m/s, célérité du son
V_inf   = M_inf * c_inf                      # m/s

# --- Géométrie du véhicule ---
R_nez   = 0.25             # m, rayon du nez (diamètre 0.5 m)
L_corps = 1.0              # m
sigma   = 0                # 0 = 2D (dalle), 1 = axisymétrique (cylindre)

# --- Choc parabolique imposé : z = r^2 / (2 Rc) ---
# Première estimation de Rc par Billig (à vérifier), ajustée ensuite par itération
if sigma == 0:
    Rc = R_nez * 1.386 * np.exp(1.8  / (M_inf - 1)**0.75)
else:
    Rc = R_nez * 1.143 * np.exp(0.54 / (M_inf - 1)**1.2)

# --- Géométrie du choc ---
z_max = 1.5 * L_corps                    # étendue axiale tracée
r_max = np.sqrt(2 * Rc * z_max)
r = np.linspace(0.0, r_max, 400)         # r = 0 inclus pour le tracé (exclu plus tard pour Maslen)

z     = r**2 / (2 * Rc)                  # position axiale
theta = np.arctan2(Rc, r)                # angle de choc, tan(theta) = Rc / r
R_s   = Rc / np.sin(theta)**3            # rayon de courbure du choc
rho_  = r / Rc
x     = 0.5 * Rc * (rho_ * np.sqrt(1 + rho_**2) + np.arcsinh(rho_))   # abscisse le long du choc

mu    = np.arcsin(1 / M_inf)             # angle de Mach : limite M_inf sin(theta) = 1

# --- Tracés ---
fig, ax = plt.subplots(2, 2, figsize=(11, 8))

ax[0, 0].plot(z, r, 'b', label='choc')
ax[0, 0].plot(z, -r, 'b')
ax[0, 0].set_aspect('equal')
ax[0, 0].set_xlabel('z [m]'); ax[0, 0].set_ylabel('r [m]')
ax[0, 0].set_title(f'Choc parabolique, Rc = {Rc:.3f} m, M = {M_inf:g}')
ax[0, 0].grid(); ax[0, 0].legend()

ax[0, 1].plot(r, np.degrees(theta), 'b', label=r'$\theta$')
ax[0, 1].axhline(np.degrees(mu), color='r', ls='--', label=r'angle de Mach $\mu$')
ax[0, 1].set_xlabel('r [m]'); ax[0, 1].set_ylabel(r'$\theta$ [deg]')
ax[0, 1].set_title('Angle de choc'); ax[0, 1].grid(); ax[0, 1].legend()

ax[1, 0].plot(r, R_s, 'b')
ax[1, 0].set_xlabel('r [m]'); ax[1, 0].set_ylabel(r'$R_s$ [m]')
ax[1, 0].set_title('Rayon de courbure du choc'); ax[1, 0].grid()

ax[1, 1].plot(r, x, 'b')
ax[1, 1].set_xlabel('r [m]'); ax[1, 1].set_ylabel('x [m]')
ax[1, 1].set_title('Abscisse curviligne le long du choc'); ax[1, 1].grid()

plt.tight_layout()
plt.show()

print(f"rho_inf = {rho_inf:.4e} kg/m^3, c_inf = {c_inf:.2f} m/s, V_inf = {V_inf:.1f} m/s, Rc = {Rc:.4f} m")

# Etape 2 malen

psi1 = rho_inf*V_inf*r_max
psi = np.linspace(0,psi1,100)

