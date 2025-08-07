import os
import requests
from vector_store import add_document, save

REPO_URL = "https://github.com/Curiox-1/curiox-doc-claudeapi"
DOC_DIR = "/tmp/docs_raw"

def clone_repo():
    os.system(f"rm -rf /tmp/curiox-doc-claudeapi")
    os.system(f"git clone --depth=1 {REPO_URL}.git /tmp/curiox-doc-claudeapi")

def parse_text_from_file(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def process_docs():
    for root, dirs, files in os.walk(os.path.join("/tmp/curiox-doc-claudeapi", "docs_raw")):
        for f in files:
            path = os.path.join(root, f)
            text = parse_text_from_file(path)
            for chunk in text.split("\n\n"):
                if chunk.strip():
                    add_document(chunk.strip(), {"source": f})
    save()

if __name__ == "__main__":
    clone_repo()
    process_docs()