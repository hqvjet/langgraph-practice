from langgraph.graph import StateGraph

def save_architecture(app: StateGraph, filename: str = "architecture.png"):
    # Lấy binary PNG từ graph
    png_bytes = app.get_graph().draw_mermaid_png()
    filename = f"assets/{filename}"
    
    # Ghi ra file
    with open(filename, "wb") as f:
        f.write(png_bytes)
    
    print(f"Architecture saved as {filename}")