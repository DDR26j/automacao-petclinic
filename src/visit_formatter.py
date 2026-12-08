def montar_payload_visita(date: str, description: str) -> dict[str, str]:
    """Prepara e valida os dados de uma visita para o formulário /visits/new."""
    data_limpa = date.strip()
    desc_limpa = description.strip()

    if not data_limpa:
        raise ValueError("Data da visita é obrigatória")
    if not desc_limpa:
        raise ValueError("must not be blank")

    return {"date": data_limpa, "description": desc_limpa}