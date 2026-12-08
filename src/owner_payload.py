def montar_payload_owner(
    first_name: str,
    last_name: str,
    address: str,
    city: str,
    telephone: str,
) -> dict[str, str]:
    """Valida campos básicos e monta o dicionário para POST /owners/new ou /edit."""
    campos = {
        "firstName": first_name.strip(),
        "lastName": last_name.strip(),
        "address": address.strip(),
        "city": city.strip(),
        "telephone": telephone.strip(),
    }
    for chave, valor in campos.items():
        if not valor:
            raise ValueError(f"Campo obrigatório vazio: {chave}")

    if not (campos["telephone"].isdigit() and len(campos["telephone"]) == 10):
        raise ValueError("Telephone must be a 10-digit number")

    return campos