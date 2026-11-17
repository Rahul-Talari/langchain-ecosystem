from llama_index.llms. import Ollama

model=Ollama(model="llama2", base_url="http://localhost:11434")
response = model.completion("What is the capital of France?")
print(response)