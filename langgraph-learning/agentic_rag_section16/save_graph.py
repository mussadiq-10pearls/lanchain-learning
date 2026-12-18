from dotenv import load_dotenv

load_dotenv()
from pathlib import Path

from graph.graph import graph

# Generate PNG from the compiled graph
png_bytes = graph.get_graph().draw_mermaid_png()

# Save in project root
output_path = Path(__file__).resolve().parent / "agentic_rag_graph.png"

output_path.write_bytes(png_bytes)

print(f"Graph saved to: {output_path}")
