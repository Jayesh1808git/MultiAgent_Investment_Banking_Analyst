from graph.graph_builder import GraphBuilder
from graph.neo4j_service import Neo4jService

neo4j_service = Neo4jService(
    uri="bolt://localhost:7687",
    user="neo4j",
    password="password"
)

graph_builder = GraphBuilder(
    neo4j_service
)


def graph_ingestion_agent(state):

    memory = state.get(
        "memory_record",
        {}
    )

    if memory:

        graph_builder.build_graph(
            memory
        )

    return {}