from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams

# Model parameters
PARAMETERS = {
    GenParams.DECODING_METHOD: "greedy",
    GenParams.MAX_NEW_TOKENS: 256,
}

# watsonx credentials
# Note: Normally we'd need an API key, but in Skill's Network Cloud IDE will automatically handle that for you.
CREDENTIALS = {
    "url": "https://us-south.ml.cloud.ibm.com",
    "project_id": "skills-network",
    "api_key": "AIzaSyDdpBwARw3o2BdNK7NWF8e9bfESwTw5g08"  # Replace with
}

# Model IDs
GEMINI_3_5_FLASH_LITE_MODEL_ID = "gemini-3.5-flash-lite"
GEMINI_4_CARBON_MODEL_ID = "gemini-3.8-flash"
GEMINI_4_NEON_MODEL_ID = "gemini-3.8-flash"
