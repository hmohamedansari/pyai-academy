from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def run_tutor_session(user_input: str):
    # In a real app, this would use environment variables for API keys
    model = ChatOpenAI(model="gpt-4o-mini")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a friendly Python tutor. Help the user learn Python. If they ask something non-Python related, politely steer them back."),
        ("user", "{input}")
    ])
    
    chain = prompt | model | StrOutputParser()
    
    response = chain.invoke({"input": user_input})
    return response

if __name__ == "__main__":
    print("Python Tutor Active! (Type 'exit' to quit)")
    while True:
        user_text = input("You: ")
        if user_text.lower() == "exit":
            break
        print(f"Tutor: {run_tutor_session(user_text)}")
