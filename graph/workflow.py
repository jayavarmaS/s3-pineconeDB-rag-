from langgraph.graph import StateGraph

from graph.state import GraphState

from rag.retriever import retrieve_documents
from rag.response_generator import generate_response
from rag.citation_generator import generate_citations
from rag.grounding_checker import is_grounded


def retrieve_node(state):

    matches = retrieve_documents(
        state["question"]
    )

    return {
        "matches": matches
    }


def grounding_node(state):

    grounded = is_grounded(
        state["matches"]
    )

    return {
        "grounded": grounded
    }


def answer_node(state):

    if not state["grounded"]:

        return {

            "answer":
            "I could not find relevant information in the uploaded documents.",

            "citations": []

        }

    answer = generate_response(
        state["question"],
        state["matches"]
    )

    citations = generate_citations(
        state["matches"]
    )

    return {

        "answer": answer,

        "citations": citations

    }


builder = StateGraph(GraphState)

builder.add_node(
    "retrieve",
    retrieve_node
)

builder.add_node(
    "grounding",
    grounding_node
)

builder.add_node(
    "answer",
    answer_node
)

builder.set_entry_point(
    "retrieve"
)

builder.add_edge(
    "retrieve",
    "grounding"
)

builder.add_edge(
    "grounding",
    "answer"
)

graph = builder.compile()