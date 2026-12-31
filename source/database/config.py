import psycopg2
from typing import List
from config.yaml_reader import ConfigReader
from utils.pgvector import PgVector

config_reader = ConfigReader()
app_config = config_reader.read_config("./config/config.yaml")

params = app_config.get("parameters", [])

def get_params(param_name):
    return next((param.get(param_name) for param in params if param_name in param), None)

DATABASE_HOST = get_params("database_host")
DATABASE_PORT = get_params("database_port")
DATABASE_PASSWORD = get_params("database_password")
DATABASE_USER = get_params("database_user")
DATABASE_NAME = get_params("database_name")
class Database:
    def __init__(self):
        self.DB_CONFIG = {
            'host': DATABASE_HOST,
            'port': DATABASE_PORT,
            'user': DATABASE_USER,
            'password': DATABASE_PASSWORD,
            'database': DATABASE_NAME
        }
        conn = psycopg2.connect(**self.DB_CONFIG)
        conn.autocommit = True
        self.cursor = conn.cursor()
        
    def connect(self):
        DB_FOR_VECTORS = "ragbook"

        try: 
            self.cursor.execute(f"CREATE DATABASE {DB_FOR_VECTORS};")
        except psycopg2.errors.DuplicateDatabase:
            print (f'Database {DB_FOR_VECTORS} already exists.')
            
        # Create a table for storing vectors

        # Enable PG-Vector extension
        self.cursor.execute("CREATE EXTENSION IF NOT EXISTS vector;")

        # Drop the table if it already exists
        self.cursor.execute("DROP TABLE IF EXISTS sentence_embeddings;")

        # Create a table called `sentence_embeddings`
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS sentence_embeddings (
                text TEXT NOT NULL,
                embedding VECTOR(384)  -- all-MiniLM-L6-v2 produces 384-dimensional embeddings
            );
        """)

        # Create HNSW index in the table `sentence_embeddings` for efficient similarity search
        self.cursor.execute("""
            CREATE INDEX 
            ON sentence_embeddings 
            USING hnsw (embedding vector_l2_ops) 
            WITH (m = 16, ef_construction = 64);
        """)    
            
        # Insert sample sentences and their embeddings into the table `sentence_embeddings`
    def insert_embeddings(self, sentences):
        embeddings = PgVector.create_embeddings(sentences)
        for sentence, embedding in zip(sentences, embeddings):
            embedding_as_list: List[float] = embedding.tolist()
            self.cursor.execute(
                "INSERT INTO sentence_embeddings (text, embedding) VALUES (%s, %s::vector)",
                (sentence, embedding_as_list)
                    )
                            
                            # Take a sneak peek at the table contents
        self.cursor.execute("SELECT text, embedding FROM sentence_embeddings;")
        rows = self.cursor.fetchall()
        for row in rows:
            print(row)