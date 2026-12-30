import spacy 
from config.yaml_reader import ConfigReader

config_reader = ConfigReader()
app_config = config_reader.read_config("./config/config.yaml")

params = app_config.get("configuration_parameters", [])

def get_params(param_name):
    return next((param.get(param_name) for param in params if param_name in param), None)

TXT_PATH = get_params("txt_path")

class Chunker:
    def __init__(self):
        self.nlp = spacy.load('pt_core_news_lg')
        self.txt_path = TXT_PATH
        
    def chunk(self):
        with open(self.txt_path, encoding="utf-8") as f:
            text = f.read()
            doc = self.nlp(text)
            for sent in doc.sents:
                print(sent.text)
            #return sent.text
            
if __name__ == "__main__":
    Chunker().chunk()