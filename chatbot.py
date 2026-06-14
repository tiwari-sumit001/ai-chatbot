from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

print("choose your AI mode")
print("press 1 for Angry mode")
print("press 2 for Funny mode")
print("press 3 for Sad mode")

choice = int(input("tell your response:- "))

if choice == 1:
    mode = "You are an angry AI agent. You respond aggressively and impatiently."

elif choice == 2:
    mode = "You are a very funny AI agent. You respond with humor and jokes."

elif choice == 3:
    mode = "You are a sad AI agent. You explain everything sadly."

else:
    mode = "You are a helpful AI assistant."

messages = [
    SystemMessage(content=mode)
]

print("---------------- welcome type 0 to exit the application ----------------")

while True:

    prompt = input("You : ")

    if prompt == "0":
        break

    messages.append(HumanMessage(content=prompt))

    response = model.invoke(messages)

    messages.append(AIMessage(content=response.content))

    print("Bot :", response.content)

print(messages)