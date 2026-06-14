# gemini keley hai niche....

# from dotenv import load_dotenv
# load_dotenv()

# from langchain.chat_models import init_chat_model

# model = init_chat_model("google_genai:gemini-2.5-flash")

# response = model.invoke("Give me a paragraph on Machine Learning")

# print(response.content)

# groq keley hai niche.......

# from dotenv import load_dotenv
# load_dotenv()

# from langchain.chat_models import init_chat_model

# model = init_chat_model("groq:openai/gpt-oss-120b")

# response = model.invoke("What is Machine Learning?")

# print(response.content)

# mistral keley hai niche........

from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(
    model="mistral-small-latest",temperature=10,max_tokens=30
)

response = model.invoke("write a poem on ai")

print(response.content)


#. temperature kya hota hai?

# Ye model ki creativity/randomness control karta hai.

# temperature=0 → same, predictable, factual answers
# temperature=0.2 → coding, debugging, technical work
# temperature=0.7 → normal chatbot
# temperature=1.0 → creative writing
# temperature>1 → bahut random

#  max_tokens kya hota hai?

# Ye response ki maximum length limit karta hai.

# max_tokens=30

# Matlab model lagbhag 30 tokens (≈20–25 words) ke baad ruk jayega