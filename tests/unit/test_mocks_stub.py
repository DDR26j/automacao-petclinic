# Mocks ou Stub (item extra)
from src.url_parser import extrair_owner_id
from types import SimpleNamespace
import requests

def buscar_detalhes_owner(session: requests.Session, base_url: str, owner_id: str) -> dict:
    """Consulta os detalhes de um Owner via sessão HTTP."""
    resp = session.get(f"{base_url}/owners/{owner_id}", timeout=5)
    resp.raise_for_status()
    return {"status_code": resp.status_code, "url": resp.url, "body": resp.text}


def test_extrair_owner_id_com_jsessionid():
    url_com_sessao = "http://localhost:8080/owners/12;jsessionid=F848767334D6C85D22DA83CC7C9DFFDB"
    assert extrair_owner_id(url_com_sessao) == "12"


def test_buscar_detalhes_owner_com_stub_http(monkeypatch):
    """Usa um stub no método get da sessão para isolar a dependência externa HTTP."""
    fake_response = SimpleNamespace(
        status_code=200,
        url="http://localhost:8080/owners/12",
        text="<html><body><h2>Owner Information</h2></body></html>",
        raise_for_status=lambda: None,
    )

    def stub_get(url, timeout=5):
        assert url == "http://localhost:8080/owners/12"
        return fake_response

    session = requests.Session()
    monkeypatch.setattr(session, "get", stub_get)

    resultado = buscar_detalhes_owner(session, "http://localhost:8080", "12")
    assert resultado["status_code"] == 200
    assert "Owner Information" in resultado["body"]
    session.close()