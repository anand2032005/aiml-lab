def is_consistent(assignment,value,constraints):
    for constraint in constraints:
        if not constraint(assignment,value):
            return False
    return True

def select_unassigned(assignment,variables):
    for variable in variables:
        if variable not in assignment:
            return variable
        
def backtrack(assignment,variables,domains,constraints):
    if len(assignment) == len(variables):
        return assignment
    
    variable = select_unassigned(assignment,variables)
    for value in domains[variable]:
        if is_consistent(assignment,value,constraints):
            assignment[variable] = value

            result = backtrack(assignment,variables,domains,constraints)
            if result:
                print(result)
            
            assignment.pop(variable)
    return None

def example_constraint(assignment,value):
    for var,val in assignment.items():
        if val == value:
            return False
    return True
def add_constraint(assignment,value):
    return assignment['X1'] + assignment['X2'] == assignment['X3']
if __name__ == '__main__':
    variables = ['X1', 'X2', 'X3'] 
 
    # Define domains 
    domains = { 
        'X1': [1, 2, 3], 
        'X2': [1, 2, 3], 
        'X3': [1, 2, 3] 
    } 
 
    # Define constraints 
    constraints = [example_constraint,add_constraint] 
 
    # Solve CSP 
    assignment = {} 
    solution = backtrack(assignment, variables, domains, constraints)