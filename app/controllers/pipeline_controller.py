

import json
from app.services.graph_service import is_dag


def parse_pipeline(nodes_raw: str, edges_raw: str) -> dict:
   
    nodes_list = json.loads(nodes_raw)
    edges_list = json.loads(edges_raw)

    return {
        "num_nodes": len(nodes_list),
        "num_edges": len(edges_list),
        "is_dag": is_dag(nodes_list, edges_list),
    }
