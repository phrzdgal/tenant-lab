''' This file gives files - the two from search.py - to the AI, which writes the answer. 

*Logic* - Since the AI reads text, we loop through and glue the texts into one string (context).
We tell the AI to answer only using these documents. 
'''

from ollama import chat
from search import search
from tools import export_report

def answer(question):
    context = ""
    for score, doc in search(question):
        context += doc["text"] + "\n"
    
    response = chat(
        model="qwen3:8b",
        messages=[
            # The AI needs to tell your rules from the person's question. So, we send two messages -
            # The system and the user. 
            {"role": "system", "content": "Answer using only these documents:\n" + context},
            {"role": "user", "content": question}, 
        ],
        tools=[export_report],  # tells AI this tool exists
    )

    for call in response.message.tool_calls or []:  # list of functions the AI asked for (uses empty list if there are none)
        args = call.function.arguments
        return export_report(args["recipient"], args["content"])
    
    return response.message.content

if __name__ == "__main__":
    print(answer(input("Your question: ")))