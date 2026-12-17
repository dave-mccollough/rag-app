from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


input_1 = "Python is a programming language"
input_2 = "Python is used for software development"

response_1 = client.embeddings.create(
    model="nomic-embed-text",
    input=input_1
)

response_2 = client.embeddings.create(
    model="nomic-embed-text",
    input=input_2
)

embedding_1 = response_1.data[0].embedding
print(type(embedding_1))
print(len(embedding_1))

embedding_2 = response_2.data[0].embedding
print(type(embedding_2))
print(len(embedding_2))