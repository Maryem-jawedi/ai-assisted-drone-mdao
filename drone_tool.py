
from gemseo import create_scenario, create_design_space

from drone_disciplines import (
    MassDiscipline,
    PowerEnduranceDiscipline
)


def optimize_drone(min_endurance: float = 20.0) -> dict:
    """
    Optimize the drone battery capacity.

    Args:
        min_endurance: Minimum required flight time in minutes.

    Returns:
        Dictionary containing the optimal drone parameters.
    """
    # Check whether the requested endurance is achievable
    max_capacity = 200.0
    max_mass = 1.2 + max_capacity / 200.0
    max_power = 100.0 * max_mass
    max_endurance = 60.0 * max_capacity / max_power

    if min_endurance > max_endurance:
        return {
            "status": "infeasible",
            "reason": "Requested endurance exceeds the maximum achievable endurance.",
            "required_endurance_min": min_endurance,
            "maximum_endurance_min": round(max_endurance, 2),
            "maximum_capacity_wh": max_capacity
        }
    # 1. Create disciplines
    mass_discipline = MassDiscipline()
    power_discipline = PowerEnduranceDiscipline()

    # 2. Configure numerical Jacobian approximation
    mass_discipline.set_jacobian_approximation()
    power_discipline.set_jacobian_approximation()

    disciplines = [
        mass_discipline,
        power_discipline
    ]

    # 3. Define the design space
    design_space = create_design_space()

    design_space.add_variable(
        "capacity",
        lower_bound=20.0,
        upper_bound=200.0,
        value=100.0
    )

    # 4. Create the optimization scenario
    scenario = create_scenario(
        disciplines,
        "capacity_objective",
        design_space,
        formulation_name="DisciplinaryOpt"
    )

    # 5. Define the constraint
    scenario.add_constraint(
        "endurance",
        constraint_type="ineq",
        value=min_endurance + 0.001,
        positive=True
    )

    # 6. Configure and execute optimization
    scenario.set_algorithm(
        algo_name="SLSQP",
        max_iter=100
    )

    scenario.execute()

    # 7. Extract optimal design
    optimal_capacity = float(
        scenario.optimization_result.x_opt[0]
    )

    # 8. Calculate final drone characteristics
    total_mass = 1.2 + optimal_capacity / 200.0
    power = 100.0 * total_mass
    endurance = 60.0 * optimal_capacity / power

    # 9. Return structured results
    return {
	"status": (
    		"success"
    		if scenario.optimization_result.is_feasible
    		and endurance >= min_endurance
    		and "closer than ftol" in str(
        		scenario.optimization_result.message
    		)
    		else "warning"
	),
        "optimal_capacity_wh": round(optimal_capacity, 2),
        "total_mass_kg": round(total_mass, 2),
        "power_w": round(power, 2),
        "endurance_min": round(endurance, 2),
        "required_endurance_min": min_endurance,
        "optimization_status": str(scenario.optimization_result.status),
        "feasible": scenario.optimization_result.is_feasible
    }


# Direct test
if __name__ == "__main__":
    result = optimize_drone(min_endurance=20.0)

    print("\n===== DRONE TOOL RESULTS =====")

    for key, value in result.items():
        print(f"{key}: {value}")
