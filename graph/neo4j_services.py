from neo4j import GraphDatabase


class Neo4jService:

    def __init__(

        self,
        uri,
        user,
        password

    ):

        self.driver = (
            GraphDatabase.driver(
                uri,
                auth=(
                    user,
                    password
                )
            )
        )

    def create_company(

        self,
        company

    ):

        query = """
        MERGE (c:Company {
            name:$company
        })
        """

        with self.driver.session() as session:

            session.run(
                query,
                company=company
            )