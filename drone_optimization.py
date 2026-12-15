import numpy as np

from gemseo import create_scenario

from drone_disciplines import (
    MassDiscipline,
    PowerEnduranceDiscipline
)

# 1. Create the disciplines
mass_discipline = MassDiscipline()
power_discipline = PowerEnduranceDiscipline()

disciplines = [
    mass_discipline,
    power_discipline
]
# Approximation numerique des Jacobiennes
mass_discipline.set_jacobian_approximation()
power_discipline.set_jacobian_approximation()
# 2. Define the design space
from gemseo import create_design_space

design_space = create_design_space()
design_space.add_variable(
    "capacity",
    lower_bound=20.0,
    upper_bound=200.0,
    value=100.0
)
# 3. Create the optimization scenario
scenario = create_scenario(
    disciplines,
    "capacity_objective",
    design_space,
    formulation_name="DisciplinaryOpt"
)

# 4. Add the endurance constraint
scenario.add_constraint(
    "endurance",
    constraint_type="ineq",
    value=20.0,
    positive=True
)

# 5. Configure the optimization algorithm
scenario.set_algorithm(
    algo_name="SLSQP",
    max_iter=100
)
# 6. Run the optimization
scenario.execute()

# 7. Display the results
print("\n===== DRONE OPTIMIZATION RESULTS =====")

print("Optimal design:")
print(scenario.optimization_result.x_opt)

print("\nOptimal objective:")
print(scenario.optimization_result.f_opt)
