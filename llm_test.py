from model import llama_response, granite_response, mistral_response

def call_all_models(system_prompt, user_prompt):
    GEMINI_3_5_FLASH_LITE_result = GEMINI_3_5_FLASH_LITE_response(system_prompt, user_prompt)
    GEMINI_4_CARBON_result = GEMINI_4_CARBON_response(system_prompt, user_prompt)
    GEMINI_4_NEON_result = GEMINI_4_NEON_response(system_prompt, user_prompt)

    print("GEMINI_3_5_FLASH_LITE Response:\n", GEMINI_3_5_FLASH_LITE_result.content)
    print("\nGEMINI_4_CARBON Response:\n", GEMINI_4_CARBON_result.content)
    print("\nGEMINI_4_NEON Response:\n", GEMINI_4_NEON_result.content)

# Example call to test all models
call_all_models("You are a helpful assistant who provides concise and accurate answers", "What is the capital of Canada? Tell me a cool fact about it as well")
