import numpy as np
from gemseo.core.discipline import Discipline


class MassDiscipline(Discipline):
    """Calculates the total mass of the drone."""

    def __init__(self):
        super().__init__()

        self.io.input_grammar.update_from_names(["capacity"])

        self.io.output_grammar.update_from_names([
            "total_mass",
            "capacity_objective"
        ])

        self.io.input_grammar.defaults = {
            "capacity": np.array([100.0])
        }

    def _run(self, input_data):
        capacity = input_data["capacity"]

        fixed_mass = 1.2
        battery_mass = capacity / 200.0
        total_mass = fixed_mass + battery_mass

        return {
            "total_mass": total_mass,
            "capacity_objective": capacity
        }

class PowerEnduranceDiscipline(Discipline):
    """Calculates the required power and drone endurance."""

    def __init__(self):
        super().__init__()

        self.io.input_grammar.update_from_names(
            ["capacity", "total_mass"]
        )
        self.io.output_grammar.update_from_names(
            ["power", "endurance"]
        )

        self.io.input_grammar.defaults = {
            "capacity": np.array([100.0]),
            "total_mass": np.array([1.7])
        }

    def _run(self, input_data):
        capacity = input_data["capacity"]
        total_mass = input_data["total_mass"]

        power = 100.0 * total_mass
        endurance = 60.0 * capacity / power

        return {
            "power": power,
            "endurance": endurance
        }


if __name__ == "__main__":
    mass_discipline = MassDiscipline()
    power_discipline = PowerEnduranceDiscipline()

    # Test avec une batterie de 100 Wh
    capacity = np.array([100.0])

    # Étape 1 : calcul de la masse
    mass_result = mass_discipline.execute({
        "capacity": capacity
    })

    total_mass = mass_result["total_mass"]

    # Étape 2 : calcul de la puissance et de l'autonomie
    power_result = power_discipline.execute({
        "capacity": capacity,
        "total_mass": total_mass
    })

    print("\nRésultats du drone :")
    print("Battery capacity:", capacity, "Wh")
    print("Total mass:", total_mass, "kg")
    print("Power:", power_result["power"], "W")
    print("Endurance:", power_result["endurance"], "minutes")
