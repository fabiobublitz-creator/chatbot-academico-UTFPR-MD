def main(dados_json: list) -> dict:
    texto_formatado = ""
    
    if isinstance(dados_json, list):
        for item in dados_json:
            title = item.get("title", "")
            body = item.get("body", "")
            href = item.get("href", "")
            texto_formatado += f"- **{title}**\n  Resumo: {body}\n  Link: {href}\n\n"
    
    return {
        "result": texto_formatado
    }