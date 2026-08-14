from backend.rag.retriever import search_documents


def main():

    print("=" * 60)
    print("LEGAL AI - SEMANTIC SEARCH")
    print("=" * 60)

    query = input(
        "\nEnter your legal question: "
    )

    print("\nSearching legal documents...")

    results = search_documents(
        query,
        n_results=5
    )

    if not results:
        print("\nNo relevant documents found.")
        return

    print(
        f"\nFound {len(results)} relevant results."
    )

    for i, result in enumerate(
        results,
        start=1
    ):

        print("\n" + "=" * 60)

        print(f"RESULT {i}")

        print("=" * 60)

        metadata = result["metadata"]

        print(
            f"\nSource: "
            f"{metadata.get('source', 'Unknown')}"
        )

        print(
            f"Document Type: "
            f"{metadata.get('document_type', 'Unknown')}"
        )

        print(
            f"Chunk: "
            f"{metadata.get('chunk_index', 'Unknown')}"
        )

        print(
            f"Distance: "
            f"{result['distance']:.4f}"
        )

        print("\nRelevant text:")

        print(
            result["text"]
        )


if __name__ == "__main__":
    main()