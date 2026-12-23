import ollama
options = {
    "temperature": 0.0,     # greedy ≈ temperature 0
    "num_predict": 100      # max tokens
}

text = """
<|begin_of_text|><|start_header_id|>system<|end_header_id|>
You are an expert assistant who provides concise and accurate answers.<|eot_id|>

<|start_header_id|>user<|end_header_id|>
What is the capital of Canada?<|eot_id|>

<|start_header_id|>assistant<|end_header_id|>
"""
# Model call
response = ollama.chat(
    model="llama3",   # replace granite model
    messages=[
        {"role": "user", "content": text}
    ],
    options=options
)

print(response['message']['content'])
