import chromadb
from chromadb.utils import embedding_functions
import os

def setup_database():
    # 1. Initialize local ChromaDB on your M3 Mac
    client = chromadb.PersistentClient(path="./chroma_db")

    # 2. Create a collection (a table for vectors)
    collection = client.get_or_create_collection(name="data_dictionary")

    # 3. Read your DDLs
    with open("schemas/snowflake_ddls.sql", "r") as file:
        ddl_content = file.read()

    # 4. In a real app, you'd chunk this better, but for testing, we split by table
    tables = ddl_content.split('-- ')[1:] 

    # 5. Load into vector database
    for i, table in enumerate(tables):
        collection.add(
            documents=[table],
            ids=[f"table_{i}"]
        )
    print("Schema successfully loaded into ChromaDB!")

if __name__ == "__main__":
    setup_database()
