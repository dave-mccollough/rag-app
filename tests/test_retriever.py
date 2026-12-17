from retriever import load_documents, retrieve

documents = load_documents()
for name, text in documents.items():
    print(f"Document: {name}")
    print(text)
    print("-" * 40)


filename,content = retrieve("weather")
print("Filename:", filename)
print()
print("Content:",content)
