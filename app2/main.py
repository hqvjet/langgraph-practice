from langgraph.graph import StateGraph, START, END
from app2.context import Context
from app2.node import handle_input, square_root_node, equation_node, square_root_validate_node, equation_validate_node
from utils import save_architecture

graph = StateGraph(Context)

graph.add_node('square_root_node', square_root_node)
graph.add_node('equation_node', equation_node)
graph.add_node('square_root_validate_node', square_root_validate_node)
graph.add_node('equation_validate_node', equation_validate_node)
graph.add_node('route_node', lambda state: state)

graph.add_edge(START, 'route_node')
graph.add_conditional_edges(
    'route_node',
    path=handle_input,
    path_map={
        'square_root': 'square_root_validate_node',
        'equation': 'equation_validate_node',
        'missing': END
    }
)
graph.add_edge('square_root_validate_node', 'square_root_node')
graph.add_edge('equation_validate_node', 'equation_node')
graph.add_edge('equation_node', END)
graph.add_edge('square_root_node', END)
graph.add_edge('route_node', END)

app = graph.compile()

save_architecture(app, filename='app2_architecture.png')

res = app.invoke({'x': 2.3})
print(res['result'])