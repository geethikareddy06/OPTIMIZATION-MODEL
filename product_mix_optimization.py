from pulp import LpMaximize, LpProblem, LpVariable, lpSum, value

# Business Problem Example: Maximize profit by selecting quantities of products to manufacture under resource constraints

# Products and profit per unit
products = ['A', 'B']
profit_per_unit = {'A': 25, 'B': 40}

# Resource (e.g., hours or material) required per product unit
labor_hours = {'A': 2, 'B': 3}
materials = {'A': 3, 'B': 4}

# Total resources available
total_labor_hours = 120
total_materials = 150

# Initialize problem
prob = LpProblem("Maximize_Profit_Product_Mix", LpMaximize)

# Decision variables: number of units for each product
units = {p: LpVariable(f'units_{p}', lowBound=0, cat='Integer') for p in products}

# Objective function: Maximize total profit
prob += lpSum([profit_per_unit[p] * units[p] for p in products]), "Total_Profit"

# Resource Constraints
prob += lpSum([labor_hours[p] * units[p] for p in products]) <= total_labor_hours, "Labor_Hours_Constraint"
prob += lpSum([materials[p] * units[p] for p in products]) <= total_materials, "Materials_Constraint"

# (Optional) Maximum demand constraints for the market
prob += units['A'] <= 40, "Demand_limit_A"
prob += units['B'] <= 30, "Demand_limit_B"

# Solve the problem
prob.solve()

# Results
print("Optimal Product Mix:")
for p in products:
    print(f"Produce {int(units[p].varValue)} units of Product {p}")
print(f"Maximum Profit: ${value(prob.objective):.2f}")