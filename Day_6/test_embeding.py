from openai import OpenAI


clinet = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def create_embeddding(content):

    response= clinet.embeddings.create(
        model="nomic-embed-text",
        input=content
    ).data[0].embedding

    
    return response