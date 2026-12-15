import numpy as np
from gemseo import create_discipline, create_mda

# 1. Créer les disciplines
discipline_1 = create_discipline("Sellar1")
discipline_2 = create_discipline("Sellar2")

disciplines = [discipline_1, discipline_2]

# 2. Créer le solveur MDA
mda = create_mda("MDAJacobi", disciplines)

# 3. Préparer les données sous forme de tableaux NumPy
input_data = {
    "x_shared": np.array([1.0, 0.0]),
    "x_1": np.array([0.0]),
    "x_2": np.array([0.0])
}

# 4. Exécuter le MDA
results = mda.execute(input_data)

# 5. Afficher les résultats
print("\nRésultats du MDA :")

for name, value in results.items():
    print(f"{name} = {value}")

print("\nMDA terminé.")
