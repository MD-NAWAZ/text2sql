import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.docstore.document import Document
from config import DOCS_PATH,CHROMA_PERSIST_DIR, EMBEDDING_MODEL

def build_chroma_index(doc_folder = DOCS_PATH,persist_dir = CHROMA_PERSIST_DIR):
    embeddings = HuggingFaceEmbeddings(model_name = EMBEDDING_MODEL)

    docs = []
    for file in os.listdir(doc_folder):
        f = os.path.join(doc_folder,file)
        if os.path.isfile(f):
            with open (f, "r", encoding="utf-8") as f:
                docs.append(Document(page_content=f.read(),metadata={"source":file}))
    
    vectordb = Chroma.from_documents(documents=docs, embedding=embeddings, persist_directory=persist_dir)
    vectordb.persist()
    return vectordb 

def load_chroma_index(persist_dir = CHROMA_PERSIST_DIR):
    embeddings = HuggingFaceEmbeddings(model_name = EMBEDDING_MODEL)
    return Chroma(persist_directory=str(persist_dir),embedding_function=embeddings)