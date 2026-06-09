import os

from neo4j import GraphDatabase


class Neo4jManager:

    def __init__(self):

        self.driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI", "bolt://localhost:7687"),
            auth=(
                os.getenv("NEO4J_USER", "neo4j"),
                os.getenv("NEO4J_PASSWORD", "password"),
            ),
        )

    def close(self):

        self.driver.close()

    def create_constraints(self):

        queries = [
            """
            CREATE CONSTRAINT file_path_unique
            IF NOT EXISTS
            FOR (f:File)
            REQUIRE f.path IS UNIQUE
            """,
            """
            CREATE CONSTRAINT class_name_unique
            IF NOT EXISTS
            FOR (c:Class)
            REQUIRE c.name IS UNIQUE
            """,
            """
            CREATE CONSTRAINT function_name_unique
            IF NOT EXISTS
            FOR (fn:Function)
            REQUIRE fn.name IS UNIQUE
            """,
        ]

        with self.driver.session() as session:

            for query in queries:

                session.run(query)

    def create_constraints(self):

        queries = [
            """
            CREATE CONSTRAINT file_path_unique
            IF NOT EXISTS
            FOR (f:File)
            REQUIRE f.path IS UNIQUE
            """,
            """
            CREATE CONSTRAINT class_name_unique
            IF NOT EXISTS
            FOR (c:Class)
            REQUIRE c.name IS UNIQUE
            """,
            """
            CREATE CONSTRAINT function_name_unique
            IF NOT EXISTS
            FOR (fn:Function)
            REQUIRE fn.name IS UNIQUE
            """,
        ]

        with self.driver.session() as session:

            for query in queries:

                session.run(query)

    def store_graph(self, graph_data):

        with self.driver.session() as session:

            for file_data in graph_data:

                session.execute_write(self._store_file_data, file_data)

    @staticmethod
    def _store_file_data(tx, file_data):

        file_path = file_data["file_path"]

        tx.run(
            """
            MERGE (f:File {
                path:$path
            })
            """,
            path=file_path,
        )

        for cls in file_data["classes"]:

            tx.run(
                """
                MATCH (f:File {
                    path:$file_path
                })

                MERGE (c:Class {
                    name:$class_name
                })

                MERGE
                (f)-[:CONTAINS]->(c)
                """,
                file_path=file_path,
                class_name=cls["name"],
            )

        for fn in file_data["functions"]:

            tx.run(
                """
                MATCH (f:File {
                    path:$file_path
                })

                MERGE (func:Function {
                    name:$function_name
                })

                MERGE
                (f)-[:CONTAINS]->(func)
                """,
                file_path=file_path,
                function_name=fn["name"],
            )

        for imp in file_data["imports"]:

            tx.run(
                """
                MATCH (f:File {
                    path:$file_path
                })

                MERGE (i:Import {
                    name:$import_name
                })

                MERGE
                (f)-[:IMPORTS]->(i)
                """,
                file_path=file_path,
                import_name=imp,
            )

        for call in file_data["calls"]:

            tx.run(
                """
                MERGE (caller:Function {
                    name:$caller
                })

                MERGE (callee:Function {
                    name:$callee
                })

                MERGE
                (caller)-[:CALLS]->(callee)
                """,
                caller=call["caller"],
                callee=call["callee"],
            )

    def get_repo_stats(self):

        query = """
        MATCH (n)
        RETURN
            count(n) AS total_nodes
        """

        with self.driver.session() as session:

            result = session.run(query)

            return result.single().data()

    def get_graph_summary(self):

        with self.driver.session() as session:

            classes = session.run("""
                MATCH (c:Class)
                RETURN count(c) as count
                """).single()["count"]

            functions = session.run("""
                MATCH (f:Function)
                RETURN count(f) as count
                """).single()["count"]

            calls = session.run("""
                MATCH ()-[r:CALLS]->()
                RETURN count(r) as count
                """).single()["count"]

            return {
                "classes": classes,
                "functions": functions,
                "calls": calls,
            }

    def get_function_dependencies(self, function_names: list[str]):

        query = """
        MATCH (f:Function)-[:CALLS]->(called:Function)
        WHERE f.name IN $function_names

        RETURN
            f.name as function_name,
            collect(called.name) as dependencies
        """

        with self.driver.session() as session:

            result = session.run(query, function_names=function_names)

            return [dict(row) for row in result]

    def get_repository_architecture(
        self,
        repo_id: str
    ):
        query = """
        MATCH (f:File)

        OPTIONAL MATCH
        (f)-[:CONTAINS]->(fn:Function)

        OPTIONAL MATCH
        (fn)-[:CALLS]->(called)

        RETURN
            f.path as file,
            collect(distinct fn.name) as functions,
            collect(distinct called.name) as dependencies
        """

        with self.driver.session() as session:

            result = session.run(query)

            return [dict(record) for record in result]