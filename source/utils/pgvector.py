from typing import List
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from config.yaml_reader import ConfigReader
from database.config import Database

config_reader = ConfigReader()
app_config = config_reader.read_config("./config/config.yaml")

params = app_config.get("parameters", [])

def get_params(param_name):
    return next((param.get(param_name) for param in params if param_name in param), None)

MODEL_EMBEDDINGS = get_params("model_embeddings")
    
class PgVector():
    def __init__(self):
        self.model_embeddings = MODEL_EMBEDDINGS
    
    def create_embeddings(self, sentences):
        model = SentenceTransformer(self.model_embeddings)
        embeddings = model.encode(sentences)
        return embeddings