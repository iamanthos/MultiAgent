def research_merger_node(state):

    merged = f"""
=== Research A ===

{state.get("research_a","")}

=== Research B ===

{state.get("research_b","")}

=== Research C ===

{state.get("research_c","")}
"""

    print(
        "\n===== MERGED RESEARCH ====="
    )

    print(
        merged
    )

    return {
        "research":
        merged
    }