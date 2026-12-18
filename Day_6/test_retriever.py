from retriever import load_documents, retrieve

documents=load_documents()

file_name,content=  retrieve("Python")
print(file_name)
print(content)