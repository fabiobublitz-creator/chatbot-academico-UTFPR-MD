import re

def main(LLM2: str) -> dict:
    # Remove qualquer conteúdo entre <think> e </think> incluindo as tags
    texto_limpo = re.sub(r'<think>.*?</think>', '', LLM2, flags=re.DOTALL).strip()
    
    return {
        "result": texto_limpo
    }
