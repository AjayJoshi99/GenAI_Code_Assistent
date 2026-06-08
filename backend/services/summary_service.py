from vectore_store.vector_store import get_summary_chunks
from utils.neo4j_manager import Neo4jManager
from groq import Groq
from core.config import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)

class SummaryService:

    def __init__(self):

        self.neo4j = Neo4jManager()

    def build_context(self):

        graph_stats = self.neo4j.get_graph_summary()

        chunks = get_summary_chunks(20)

        context = f"""
        Repository Statistics:

        Classes: {graph_stats['classes']}
        Functions: {graph_stats['functions']}
        Function Calls: {graph_stats['calls']}

        Code Samples:

        {" ".join(chunks)}
        """

        return context
    
    def generate_summary(self):

        context = self.build_context()

        prompt = f"""
        Analyze the repository and provide:

        1. Project purpose
        2. Architecture
        3. Main modules
        4. Important classes
        5. Important functions
        6. Data flow
        7. Technologies used
        8. Improvement suggestions

        Repository Context:

        {context}
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content