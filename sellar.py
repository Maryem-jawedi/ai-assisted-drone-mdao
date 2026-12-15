import numpy as np
from gemseo import create_discipline

# Créer les deux disciplines
discipline_1 = create_discipline("Sellar1")
discipline_2 = create_discipline("Sellar2")

# Afficher les interfaces
print("D1 inputs:", discipline_1.io.input_grammar)
print("D1 outputs:", discipline_1.io.output_grammar)
print("D2 inputs:", discipline_2.io.input_grammar)
print("D2 outputs:", discipline_2.io.output_grammar)

# Exécuter la première discipline
result_1 = discipline_1.execute({
    "x": np.array([1.0, 1.0]),
    "y_2": np.array([1.0])
})

print("\nRésultat Discipline 1:")
print(result_1)

# Exécuter la deuxième discipline
result_2 = discipline_2.execute({
    "y_1": result_1["y_1"]
})

print("\nRésultat Discipline 2:")
print(result_2)
