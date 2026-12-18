from pathlib import Path
from test_embeding import create_embeddding



#//! this function help to load all the document from the data folder and store in the form of dic
def load_documents ():
    documents={}
    folder=Path("Data") #//! path of the folder where documennt are there 
    for file in folder.glob("*.txt"):
        documents[file.name]=file.read_text(encoding="utf-8")

    return documents



#//! this function retrieve the similiar word from the document
def retrieve(documents):
    embedded_documents={}
    for file_name, content in documents.items():
        embedded_documents[file_name]=create_embeddding(content)

    return embedded_documents
