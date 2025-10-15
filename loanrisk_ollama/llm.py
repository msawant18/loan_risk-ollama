import os
from langchain_community.llms import Ollama

def get_llm():
    return Ollama(model=os.getenv('OLLAMA_MODEL','llama3.1'), base_url=os.getenv('OLLAMA_BASE_URL','http://localhost:11434'))

SYSTEM='You are a careful risk analyst. Explain vintages & survival analysis clearly; no financial advice.'

def narrate(summary: dict)->str:
    llm=get_llm()
    prompt=f"{SYSTEM}\n\nSummary JSON:\n{summary}\n\nWrite 6-10 bullets and a 2-sentence TL;DR."
    return llm.invoke(prompt)
