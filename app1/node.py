from app1.context import Context

def first_node(state: Context) -> Context:
    """
    Function to append the user's name to the message.
    This is the first node in the graph.
    """
    state['message'] = f"{state['name']}, welcome to the system!"
    return state

def second_node(state: Context) -> Context:
    """
    Function to append the user's age to the message.
    This is the second node in the graph.
    """
    state['message'] += f" You are {state['age']} years old"
    return state

def third_node(state: Context) -> Context:
    """
    Function to append the user's skills to the message.
    This is the third node in the graph.
    """
    state['message'] += "You have skills in: "
    for skill in state['skills']:
        state['message'] += f"\n- {skill}"
    return state