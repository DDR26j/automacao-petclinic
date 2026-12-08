import uuid
from datetime import date, timedelta
from playwright.sync_api import expect


def _criar_owner_e_ir_detalhes(page, ui_base_url):
    suffix = uuid.uuid4().hex[:6]
    page.goto(f"{ui_base_url}/owners/new")
    page.locator("input[name='firstName']").fill(f"Tutor{suffix}")
    page.locator("input[name='lastName']").fill(f"Pet{suffix}")
    page.locator("input[name='address']").fill("Av. Torquato Tapajós")
    page.locator("input[name='city']").fill("Manaus")
    page.locator("input[name='telephone']").fill("9295555555")
    page.get_by_role("button", name="Add Owner").click()
    expect(page.get_by_text("Owner Information")).to_be_visible()


def test_ui_10_11_12_ct10_a_ct12_datas_nascimento_pet(page, ui_base_url):
    """CT-10, CT-11, CT-12 / REQ-03: Data hoje, futura (amanhã) e passada (ontem)."""
    hoje = date.today().isoformat()
    amanha = (date.today() + timedelta(days=1)).isoformat()
    ontem = (date.today() - timedelta(days=1)).isoformat()

    _criar_owner_e_ir_detalhes(page, ui_base_url)

    # CT-11: Data futura (AMANHÃ) deve ser bloqueada/rejeitada
    page.get_by_role("link", name="Add New Pet").click()
    pet_futuro = f"RexFuturo{uuid.uuid4().hex[:4]}"
    page.locator("input[name='name']").fill(pet_futuro)
    page.locator("input[name='birthDate']").fill(amanha)
    page.get_by_role("button", name="Add Pet").click()
    # Não deve cadastrar o pet futuro na lista de pets (data futura inválida)
    expect(page.locator("form")).to_be_visible()

    # CT-10: Data de nascimento = HOJE
    page.goto(page.url.split("/pets")[0]) if "/pets" in page.url else None
    page.get_by_role("link", name="Add New Pet").click()
    pet_hoje = f"ThorHoje{uuid.uuid4().hex[:4]}"
    page.locator("input[name='name']").fill(pet_hoje)
    page.locator("input[name='birthDate']").fill(hoje)
    page.get_by_role("button", name="Add Pet").click()
    expect(page.get_by_text(pet_hoje)).to_be_visible()

    # CT-12: Data de nascimento = ONTEM
    page.get_by_role("link", name="Add New Pet").click()
    pet_ontem = f"LunaOntem{uuid.uuid4().hex[:4]}"
    page.locator("input[name='name']").fill(pet_ontem)
    page.locator("input[name='birthDate']").fill(ontem)
    page.get_by_role("button", name="Add Pet").click()
    expect(page.get_by_text(pet_ontem)).to_be_visible()


def test_ui_13_14_ct13_e_ct14_registrar_visita(page, ui_base_url):
    """CT-13 e CT-14 / REQ-04: Validar data/descrição obrigatória e registrar visita válida."""
    ontem = (date.today() - timedelta(days=1)).isoformat()
    amanha = (date.today() + timedelta(days=1)).isoformat()
    _criar_owner_e_ir_detalhes(page, ui_base_url)

    page.get_by_role("link", name="Add New Pet").click()
    pet_name = f"Bidu{uuid.uuid4().hex[:4]}"
    page.locator("input[name='name']").fill(pet_name)
    page.locator("input[name='birthDate']").fill(ontem)
    page.get_by_role("button", name="Add Pet").click()
    expect(page.get_by_text(pet_name)).to_be_visible()

    # CT-14: Descrição vazia deve exibir "must not be blank"
    page.get_by_role("link", name="Add Visit").first.click()
    page.locator("input[name='date']").fill(amanha)
    page.locator("input[name='description']").fill("")
    page.get_by_role("button", name="Add Visit").click()
    expect(page.get_by_text("must not be blank", exact=False)).to_be_visible()

    # CT-13 (parte válida): Preencher data válida e descrição para salvar visita
    descricao = "Consulta de rotina"
    page.locator("input[name='date']").fill(amanha)
    page.locator("input[name='description']").fill(descricao)
    page.get_by_role("button", name="Add Visit").click()
    expect(page.get_by_text(descricao)).to_be_visible()