import re

def extrair_owner_id(url: str) -> str:
    """Extrai o ID numérico do Owner a partir de uma URL com ou sem ;jsessionid=."""
    match = re.search(r"/owners/(\d+)", url)
    if not match:
        raise ValueError(f"ID de owner não encontrado na URL: {url}")
    return match.group(1)