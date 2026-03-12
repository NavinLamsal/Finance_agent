class FinancialRetriever:
    def __init__(self, vector_db):
        self.vector_db = vector_db

    def get_relevant_context(self, query, k=4):
        """
        Retrieves the top 'k' most relevant snippets from the financial docs.
        Includes a safety character limit to prevent context overflow.
        """
        # Search the vector database
        docs = self.vector_db.similarity_search(query, k=k)
        
        # Combine the snippets with a safety character limit (~8000 chars covers ~2k tokens)
        context_parts = []
        current_len = 0
        max_chars = 8000 

        for doc in docs:
            if current_len + len(doc.page_content) > max_chars:
                break
            context_parts.append(doc.page_content)
            current_len += len(doc.page_content)

        return "\n---\n".join(context_parts)
