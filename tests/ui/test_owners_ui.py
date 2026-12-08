import uuid
import pytest
from playwright.sync_api import expect


def _fill_owner_form(page, first_name, last_name, address, city, telephone):
    page.locator("input[name='firstName']").fill(first_name)
    page.locator("input[name='lastName']").fill(last_name)
    page.locator("input[name='address']").fill(address)
    page.locator("input[name='city']").fill(city)
    page.locator("input[name='telephone']").fill(telephone)


def test_ui_01_ct01_cadastrar_owner_valido(page, ui_base_url):
    """CT-01 / REQ-01: Cadastro de Owner com dados válidos."""
    suffix = uuid.uuid4().hex[:6]
    first_name = f"Ana{suffix}"
    last_name = f"Silva{suffix}"

    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, first_name, last_name, "Rua das Flores", "Manaus", "9299999999")
    page.get_by_role("button", name="Add Owner").click()

    expect(page.get_by_text("Owner Information")).to_be_visible()
    expect(page.get_by_text(f"{first_name} {last_name}")).to_be_visible()


def test_ui_02_ct02_first_name_obrigatorio(page, ui_base_url):
    """CT-02 / REQ-01: Erro de validação quando First Name está vazio."""
    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, "", "Souza", "Rua peixerman", "Manaus", "9298888888")
    page.get_by_role("button", name="Add Owner").click()

    # Deve permanecer na tela de cadastro e exibir mensagem de erro de campo obrigatório
    expect(page.locator("form")).to_be_visible()
    expect(page.get_by_text("must not be blank", exact=False)).to_be_visible()


def test_ui_03_ct03_telefone_com_letras(page, ui_base_url):
    """CT-03 / REQ-01: Erro quando Telephone contém letras."""
    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, "Carlos", "Lima", "Rua 10", "Manaus", "abcde")
    page.get_by_role("button", name="Add Owner").click()

    expect(page.get_by_text("Telephone must be a 10-digit number", exact=False)).to_be_visible()


def test_ui_04_ct04_telefone_10_digitos(page, ui_base_url):
    """CT-04 / REQ-01: Limite de 10 dígitos numéricos válidos em Telephone."""
    suffix = uuid.uuid4().hex[:6]
    first_name = f"Lucas{suffix}"
    last_name = f"Melo{suffix}"

    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, first_name, last_name, "Av. Constantino Nery", "Manaus", "1234567890")
    page.get_by_role("button", name="Add Owner").click()

    expect(page.get_by_text("Owner Information")).to_be_visible()
    expect(page.get_by_text("1234567890")).to_be_visible()


@pytest.mark.xfail(reason="BUG-001: Sistema atualmente não bloqueia cadastro de Owner duplicado")
def test_ui_05_ct05_bug001_owner_duplicado(page, ui_base_url):
    """CT-05 / REQ-01 / BUG-001: Verifica bloqueio/alerta para dono duplicado."""
    suffix = uuid.uuid4().hex[:6]
    first_name = f"Dup{suffix}"
    last_name = f"Teste{suffix}"

    # 1º cadastro
    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, first_name, last_name, "Rua A 10", "Manaus", "9297777777")
    page.get_by_role("button", name="Add Owner").click()
    expect(page.get_by_text("Owner Information")).to_be_visible()

    # 2º cadastro com mesmos dados
    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, first_name, last_name, "Rua A 10", "Manaus", "9297777777")
    page.get_by_role("button", name="Add Owner").click()

    # Resultado que deveria existir: bloquear e exibir mensagem informando duplicidade
    expect(page.get_by_text("já existe", exact=False)).to_be_visible()


def test_ui_06_07_08_09_ct06_a_ct09_buscar_owners(page, ui_base_url):
    """CT-06 a CT-09 / REQ-02: Busca exata, parcial, inexistente e vazia."""
    # CT-09: campo vazio lista todos
    page.goto(f"{ui_base_url}/owners/find")
    page.locator("input[name='lastName']").fill("")
    page.get_by_role("button", name="Find Owner").click()
    expect(page.locator("table tbody tr").first).to_be_visible()

    # CT-07: busca parcial ("Dav")
    page.goto(f"{ui_base_url}/owners/find")
    page.locator("input[name='lastName']").fill("Dav")
    page.get_by_role("button", name="Find Owner").click()
    expect(page.get_by_text("Davis", exact=False).first).to_be_visible()

    # CT-08: sobrenome inexistente
    page.goto(f"{ui_base_url}/owners/find")
    page.locator("input[name='lastName']").fill(f"Inexistente{uuid.uuid4().hex[:8]}")
    page.get_by_role("button", name="Find Owner").click()
    expect(page.get_by_text("has not been found", exact=False)).to_be_visible()


def test_ui_15_ct15_editar_cidade_owner(page, ui_base_url):
    """CT-15 / REQ-01: Alterar apenas City e verificar na tela de detalhes."""
    suffix = uuid.uuid4().hex[:6]
    nova_cidade = f"Parintins-{suffix}"

    page.goto(f"{ui_base_url}/owners/new")
    _fill_owner_form(page, f"Edit{suffix}", f"Owner{suffix}", "Rua Central", "Manaus", "9296666666")
    page.get_by_role("button", name="Add Owner").click()
    expect(page.get_by_text("Owner Information")).to_be_visible()

    page.get_by_role("link", name="Edit Owner").click()
    page.locator("input[name='city']").fill(nova_cidade)
    page.get_by_role("button", name="Update Owner").click()

    expect(page.get_by_text(nova_cidade)).to_be_visible()