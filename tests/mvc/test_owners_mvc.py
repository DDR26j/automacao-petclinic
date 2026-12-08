import re
import uuid

OWNERS_ENDPOINT = "/owners"


def test_mvc_01_listar_owners(http_session, ui_base_url):
    """MVC-01 / REQ-02: GET na listagem de owners retorna 200 e corpo HTML válido."""
    resp = http_session.get(f"{ui_base_url}{OWNERS_ENDPOINT}")
    assert resp.status_code == 200
    assert "Owners" in resp.text or "Owner" in resp.text


def test_mvc_02_criar_e_buscar_owner_por_id(http_session, ui_base_url):
    """MVC-02 e MVC-03 / REQ-01 & REQ-02: POST em /owners/new cria Owner e redireciona."""
    suffix = uuid.uuid4().hex[:6]
    first_name = f"Mvc{suffix}"
    last_name = f"Test{suffix}"
    form_data = {
        "firstName": first_name,
        "lastName": last_name,
        "address": "Rua do Teste 123",
        "city": "Manaus",
        "telephone": "9291234567",
    }

    create_resp = http_session.post(f"{ui_base_url}{OWNERS_ENDPOINT}/new", data=form_data, allow_redirects=True)
    assert create_resp.status_code == 200
    assert first_name in create_resp.text
    assert last_name in create_resp.text


def test_mvc_04_atualizar_owner(http_session, ui_base_url):
    """MVC-04 / REQ-01: Busca e atualização via formulário /owners/{id}/edit."""
    suffix = uuid.uuid4().hex[:6]
    first_name = f"Upd{suffix}"
    last_name = f"Owner{suffix}"
    form_data = {
        "firstName": first_name,
        "lastName": last_name,
        "address": "Av. Brasil 10",
        "city": "Manaus",
        "telephone": "9291112233",
    }

    create_resp = http_session.post(f"{ui_base_url}{OWNERS_ENDPOINT}/new", data=form_data, allow_redirects=True)
    assert create_resp.status_code == 200

    match = re.search(r"/owners/(\d+)", create_resp.url)
    assert match is not None
    owner_id = match.group(1)

    updated_data = {**form_data, "city": "Itacoatiara"}
    edit_resp = http_session.post(
        f"{ui_base_url}{OWNERS_ENDPOINT}/{owner_id}/edit",
        data=updated_data,
        allow_redirects=True,
    )
    assert edit_resp.status_code == 200
    assert "Itacoatiara" in edit_resp.text


def test_mvc_05_cenario_erro_owner_inexistente(http_session, ui_base_url):
    """MVC-05 (Cenário negativo): GET de ID inexistente retorna status de erro e mensagem."""
    resp = http_session.get(f"{ui_base_url}{OWNERS_ENDPOINT}/99999999")
    assert resp.status_code in (400, 404, 500)
    assert resp.text.strip() != ""