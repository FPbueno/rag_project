import pymupdf
from config.yaml_reader import ConfigReader
config_reader = ConfigReader()
app_config = config_reader.read_config("./config/config.yaml")

params = app_config.get('configuration_parameters', [])

def get_params(param_name):
    return next((param.get(param_name) for param in params if param_name in param), None)

PDF_PATH = get_params('pdf_path')

class PDFParser:
    def __init__(self):
        self.pdf_path = PDF_PATH
    
    def extract_pdf(self):
        with pymupdf.open(self.pdf_path) as doc:
            with open("./data/14_habitos_de_desenvolvedores_altamente_produtivos.txt", "w") as f: 
                for page in doc:
                    text: str = page.get_text()
                    f.write(f"${text}")