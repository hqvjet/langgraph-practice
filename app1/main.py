from langgraph.graph import StateGraph, START, END
from app1.context import Context
from app1.node import first_node, second_node, third_node
from utils import save_architecture

graph = StateGraph(Context)

graph.add_node('first', first_node)
graph.add_node('second', second_node)
graph.add_node('third', third_node)

graph.add_edge(START, 'first')
graph.add_edge('first', 'second')
graph.add_edge('second', 'third')
graph.add_edge('third', END)

app = graph.compile()

save_architecture(app, filename='app1_architecture.png')

result = app.invoke({'name': 'Bob', 'age': 30, 'skills': ['Python', 'LangGraph', 'Machine Learning']})

print(result['message'])
