#from langchain_community.chat_models import ChatOllama
#from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from config import PARAMETERS, CREDENTIALS, GEMINI_3_5_FLASH_LITE_MODEL_ID, GEMINI_4_CARBON_MODEL_ID, GEMINI_4_NEON_MODEL_ID

# Define JSON output structure 
class AIResponse(BaseModel):
    summary: str = Field(description="Summary of the user's message")
    sentiment: int = Field(description="Sentiment score from 0 (negative) to 100 (positive)")
    response: str = Field(description="Suggested response to the user")

# JSON output parser
json_parser = JsonOutputParser(pydantic_object=AIResponse)

# Function to initialize a model

def initialize_model(model_id):
    return ChatGoogleGenerativeAI(
        model=model_id,
        google_api_key=CREDENTIALS.get("api_key"),
        #temperature=0.1,
        max_output_tokens=200
    )


# Initialize models
GEMINI_3_5_FLASH_LITE_llm = initialize_model(GEMINI_3_5_FLASH_LITE_MODEL_ID)
GEMINI_4_CARBON_llm = initialize_model(GEMINI_4_CARBON_MODEL_ID)
GEMINI_4_NEON_llm = initialize_model(GEMINI_4_NEON_MODEL_ID)

# Prompt templates
GEMINI_3_5_FLASH_LITE_template = PromptTemplate(
    template='''<|begin_of_text|><|start_header_id|>system<|end_header_id|>
{system_prompt}\n{format_prompt}<|eot_id|><|start_header_id|>user<|end_header_id|>
{user_prompt}<|eot_id|><|start_header_id|>assistant<|end_header_id|>
''',
    input_variables=["system_prompt", "format_prompt", "user_prompt"]
)

GEMINI_4_CARBON_template = PromptTemplate(
    template="System: {system_prompt}\n{format_prompt}\nHuman: {user_prompt}\nAI:",
    input_variables=["system_prompt", "format_prompt", "user_prompt"]
)


GEMINI_4_NEON_template = PromptTemplate(
		template="<s>[INST]{system_prompt}\n{format_prompt}\n{user_prompt}[/INST]",
    input_variables=["system_prompt", "format_prompt", "user_prompt"]
)

def get_ai_response(model, template, system_prompt, user_prompt):
    chain = template | model | json_parser
    response = chain.invoke({'system_prompt':system_prompt, 'user_prompt':user_prompt, 'format_prompt':json_parser.get_format_instructions()})
    print("Raw AI Response:", response)
    return response

# Model-specific response functions
def GEMINI_3_5_FLASH_LITE_response(system_prompt, user_prompt):
    response = get_ai_response(GEMINI_3_5_FLASH_LITE_llm, GEMINI_3_5_FLASH_LITE_template, system_prompt, user_prompt)
    return response

def GEMINI_4_CARBON_response(system_prompt, user_prompt):
    return get_ai_response(GEMINI_4_CARBON_llm, GEMINI_4_CARBON_template, system_prompt, user_prompt)

def GEMINI_4_NEON_response(system_prompt, user_prompt):
    return get_ai_response(GEMINI_4_NEON_llm, GEMINI_4_NEON_template, system_prompt, user_prompt)
