from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-image",
    google_api_key="AIzaSyDdpBwARw3o2BdNK7NWF8e9bfESwTw5g08",
    max_output_tokens=200
)

response = llm.invoke("Hello! Introduce yourself.")
print(response.content)