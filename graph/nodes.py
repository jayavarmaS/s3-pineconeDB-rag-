# LangGraph nodes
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