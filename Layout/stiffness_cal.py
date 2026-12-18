E = 180e9       # Pa
t = 28e-9       # m
nu = 0.21

sizes = [5, 10, 15, 20]

designs = {
    "Size":   [(s, s) for s in sizes],
    "Width":  [(w, 20) for w in sizes],
    "Length": [(5, L) for L in sizes],
}

results = {}

for group, beams in designs.items():
    for w_um, L_um in beams:

        w = w_um * 1e-6
        L = L_um * 1e-6

        # Flexural stiffness (N/m)
        k_flex = (
            0.007 * E * w**2 * t**2
            / ((1 - nu**2) * L**3)
        )

        # Axial stiffness (N/m)
        k_axial = 0.45 * E * t**2 / L

        results[(w_um, L_um)] = (k_flex, k_axial)

        print(
            f"{group:8s} | w={w_um:2d} um | "
            f"L={L_um:2d} um | "
            f"Flexural={k_flex:.6f} N/m | "
            f"Axial={k_axial:.4f} N/m"
        )

# Find the stiffest beams
for i, name in enumerate(["Flexural", "Axial"]):
    beam = max(results, key=lambda x: results[x][i])
    print(f"Maximum {name}: {beam} um, "
          f"{results[beam][i]:.6f} N/m")



# base
E = 180e9
nu = 0.21

hv = 0.4e-6
w = 20e-6
t = 1e-6

for L in [20e-6, 60e-6]:

    k_flex = 0.35 * E * w * t**2 * hv / (
        (1 - nu**2) * L**3
    )

    k_axial = 0.009 * E * w * t**2 / (hv * L)

    print(f"L = {L*1e6:.0f} um")
    print(f"Flexural stiffness = {k_flex:.4f} N/m")
    print(f"Axial stiffness    = {k_axial:.4f} N/m")


