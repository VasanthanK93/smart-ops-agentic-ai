import os

class ContextAgent:
    def __init__(self, knowledge_base_path):
        self.knowledge_base_path = knowledge_base_path
        self.knowledge_base = self._load_knowledge_base()

    def _load_knowledge_base(self):
        """Loads the knowledge base from a text file."""
        if not os.path.exists(self.knowledge_base_path):
            print(f"Error: Knowledge base not found at {self.knowledge_base_path}")
            return []

        with open(self.knowledge_base_path, 'r') as f:
            return f.readlines()

    def get_context(self, query):
        """
        Retrieves context from the knowledge base based on a query.
        This is a simple keyword search. It splits the query by underscore
        and checks if all parts are in the line.
        """
        relevant_context = []
        query_parts = query.lower().split('_')
        for line in self.knowledge_base:
            line_lower = line.lower()
            if all(part in line_lower for part in query_parts):
                relevant_context.append(line.strip())
        return relevant_context

if __name__ == '__main__':
    # Example usage:
    kb_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'knowledge_base.txt')
    agent = ContextAgent(knowledge_base_path=kb_path)

    # Test with a query
    query = "cpu_usage"
    context = agent.get_context(query)

    print(f"Query: {query}")
    if context:
        print("Relevant context found:")
        for line in context:
            print(f"- {line}")
    else:
        print("No relevant context found.")
