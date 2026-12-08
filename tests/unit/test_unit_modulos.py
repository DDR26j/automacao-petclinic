#Testes de unidade (item extra)
import pytest

from src.owner_payload import montar_payload_owner
from src.url_parser import extrair_owner_id
from src.visit_formatter import montar_payload_visita

def test_extrair_owner_id_url_limpa_e_com_jsessionid():
    assert extrair_owner_id("http://localhost:8080/owners/7") == "7"
    assert extrair_owner_id("http://localhost:8080/owners/15;jsessionid=ABC123XYZ") == "15"


def test_extrair_owner_id_invalido_levanta_erro():
    with pytest.raises(ValueError):
        extrair_owner_id("http://localhost:8080/owners/find")


def test_montar_payload_owner_valido_e_erros():
    payload = montar_payload_owner(
        "Ana", "Silva", "Rua A, 100", "Manaus", "9298888777"
    )
    assert payload["firstName"] == "Ana"
    assert payload["telephone"] == "9298888777"

    with pytest.raises(ValueError, match="Telephone must be a 10-digit number"):
        montar_payload_owner("Ana", "Silva", "Rua A, 100", "Manaus", "123")

    with pytest.raises(ValueError, match="Campo obrigatório vazio"):
        montar_payload_owner("", "Silva", "Rua A, 100", "Manaus", "9298888777")


def test_montar_payload_visita_valida_e_vazia():
    visita = montar_payload_visita("2026-12-10", "Vacina anual")
    assert visita == {"date": "2026-12-10", "description": "Vacina anual"}

    with pytest.raises(ValueError, match="must not be blank"):
        montar_payload_visita("2026-12-10", "   ")