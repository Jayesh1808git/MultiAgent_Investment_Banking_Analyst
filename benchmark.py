import time
import os
import sys

# Ensure the workspace directory is in python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from graph.workflow import graph

print("Import completed. Running benchmark...")
queries = [
    "What is the financial performance of the company?",
    "What are the main risks identified in the document?",
    "Verify the financial metrics of the company."
]

for i, query in enumerate(queries):
    print(f"\n--- Query {i+1}: '{query}' ---")
    start_time = time.time()
    
    # We will time each step by overriding or checking logs, but let's time the full invoke first.
    try:
        result = graph.invoke({"query": query})
        end_time = time.time()
        print(f"Total Invocation Time: {end_time - start_time:.4f} seconds")
        print("Route determined:", result.get("route"))
        print("Retrieval type determined:", result.get("retrieval_type"))
        print("Retrieved docs count:", len(result.get("retrieved_docs", [])))
        print("Memory context count:", len(result.get("memory_context", [])))
        print("Final response snippet:", result.get("final_response", "")[:200])
    except Exception as e:
        print("Failed to run query:", e)
        import traceback
        traceback.print_exc()
