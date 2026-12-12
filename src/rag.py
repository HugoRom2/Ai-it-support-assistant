def build_context(results):
    context_parts = []

    for index, result in enumerate(results, start=1):
        context_parts.append(
            f"[Source {index}]\n"
            f"Document: {result['source']}/n"
            f"Content: \n {result['content']}"
        )
    return "\n\n".join(context_parts)

def build_rag_prompt(question,results):
    context = build_context(results)

    return f"""
Techincal documentation:
{context}

User question:
{question}

Answer the user's question using the technical documentation provided above.

Cite the relevant sources using [Source 1], [Source 2], or the corresponding source number.

If the documentation does not contain enough information, acknowledge this limitation.

Do not invent technical procedures or policies.
"""