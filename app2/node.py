import math

from app2.context import Context

def handle_input(state: Context):
    if 'y' not in state and 'x' not in state:
        next_node = 'missing'
    elif 'y' not in state:
        next_node = 'square_root'
    else:
        next_node = 'equation'

    print(next_node)
    return next_node

def square_root_node(state: Context) -> Context:
    state['result'] = math.sqrt(state['x'])
    return state

def equation_node(state: Context) -> Context:
    state['result'] = state['x'] + state['y']
    return state

def square_root_validate_node(state: Context) -> Context:
    if state['x'] < 0:
        raise ValueError("Cannot compute square root of a negative number.")
    return state

def equation_validate_node(state: Context) -> Context:
    if state['y'] != state['x']:
        raise ValueError("Equation is not balanced.")
    return state