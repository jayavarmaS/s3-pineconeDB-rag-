def generate_citations(matches):

    citations = []

    for idx, match in enumerate(matches, start=1):

        citations.append({

            "id": idx,

            "source":
                match.metadata.get(
                    "source",
                    "Unknown"
                ),

            "page":
                match.metadata.get(
                    "page",
                    1
                ),

            "chunk_no":
                match.metadata.get(
                    "chunk_no",
                    idx
                ),

            "snippet":
                match.metadata.get(
                    "text",
                    ""
                )[:500],

            "url":
                f"/document/{match.metadata.get('source')}"

        })

    return citations
