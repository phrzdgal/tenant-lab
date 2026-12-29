''' File builds a company chatbot: employees ask questions, and it answers from their company's private files.
search.py finds the best matching files in documents.py.

*Logic* - The AI doesn't know your companies' files. Call search first to find the right ones
Search returns a list of airs, but the AI reads text. So, we loop through and glue the texts into
one string (context).
'''
from ollama import embed
from documents import documents

def get_embedding(text):
    result = embed(model="nomic-embed-text", input=text)
    return result.embeddings[0]

def similarity(v1, v2):
    total = 0
    for i in range(len(v1)):
        total += v1[i] * v2[i]
    return total

# function below returns two documents most likely to hold answer
def search(question, how_many=2):
    question_vector = get_embedding(question)  # turns question into numbers so it can be compared
    results = []
    for doc in documents:
        doc_vector = get_embedding(doc["text"])
        score = similarity(question_vector, doc_vector)
        results.append((score, doc))
    results.sort(key=lambda pair: pair[0], reverse = True)
    return results[:how_many]


if __name__ == "__main__":  # similar to int main() in C++ - "Only do this if I ran this file directly"
    for score, doc in search("What were the Q3 sales?"):
        print(score, doc["tenant_id"], doc["title"])