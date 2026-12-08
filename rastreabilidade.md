# Matriz de Rastreabilidade — Spring PetClinic 

Este documento estabelece a rastreabilidade completa entre os requisitos do sistema, os casos de teste do plano manual (`CT-01` a `CT-15`), o mapeamento de defeitos (`BUG-001`), os scripts de automação em Python (`pytest` + `Playwright` + `requests`) e as respectivas evidências de execução.

---

## 1. Rastreabilidade de Testes de Interface (UI — Playwright)

**Arquivo de evidência:** `evidencias/relatorio-ui.html` e `evidencias/log-ui.txt`  
**Resumo da execução:** `8 passed, 1 xfailed` (9 testes executados)

| ID Plano | Requisito | Cenário / Descrição | Script e Função Automatizada | Status / Resultado Real |
| :--- | :--- | :--- | :--- | :--- |
| **CT-01** | `REQ-01` | Cadastrar novo proprietário (Owner) com dados válidos | `tests/ui/test_owners_ui.py::test_ui_01_ct01_cadastrar_owner_valido` | **Passed** |
| **CT-02** | `REQ-01` | Validar obrigatoriedade do campo `First Name` (mensagem `"must not be blank"`) | `tests/ui/test_owners_ui.py::test_ui_02_ct02_first_name_obrigatorio` | **Passed** |
| **CT-03** | `REQ-01` | Validar rejeição de letras no campo `Telephone` (mensagem `"Telephone must be a 10-digit number"`) | `tests/ui/test_owners_ui.py::test_ui_03_ct03_telefone_com_letras` | **Passed** |
| **CT-04** | `REQ-01` | Validar cadastro com telefone contendo exatos 10 dígitos numéricos | `tests/ui/test_owners_ui.py::test_ui_04_ct04_telefone_10_digitos` | **Passed** |
| **CT-05** | `REQ-01` | Verificar bloqueio/alerta ao cadastrar proprietário duplicado (`BUG-001`) | `tests/ui/test_owners_ui.py::test_ui_05_ct05_bug001_owner_duplicado` | **XFailed** (Falha esperada documentada) |
| **CT-06** | `REQ-02` | Buscar proprietário por sobrenome exato existente | `tests/ui/test_owners_ui.py::test_ui_06_07_08_09_ct06_a_ct09_buscar_owners` | **Passed** |
| **CT-07** | `REQ-02` | Buscar proprietário por prefixo parcial de sobrenome (ex.: `"Dav"`) | `tests/ui/test_owners_ui.py::test_ui_06_07_08_09_ct06_a_ct09_buscar_owners` | **Passed** |
| **CT-08** | `REQ-02` | Buscar proprietário com campo de sobrenome vazio (listagem geral) | `tests/ui/test_owners_ui.py::test_ui_06_07_08_09_ct06_a_ct09_buscar_owners` | **Passed** |
| **CT-09** | `REQ-02` | Buscar proprietário inexistente (mensagem `"has not been found"`) | `tests/ui/test_owners_ui.py::test_ui_06_07_08_09_ct06_a_ct09_buscar_owners` | **Passed** |
| **CT-10** | `REQ-03` | Cadastrar novo Pet com data de nascimento válida (passada) | `tests/ui/test_pets_visits_ui.py::test_ui_10_11_12_ct10_a_ct12_datas_nascimento_pet` | **Passed** |
| **CT-11** | `REQ-03` | Validar rejeição de data de nascimento futura para Pet | `tests/ui/test_pets_visits_ui.py::test_ui_10_11_12_ct10_a_ct12_datas_nascimento_pet` | **Passed** |
| **CT-12** | `REQ-03` | Cadastrar novo Pet com data de nascimento igual à data atual | `tests/ui/test_pets_visits_ui.py::test_ui_10_11_12_ct10_a_ct12_datas_nascimento_pet` | **Passed** |
| **CT-13** | `REQ-04` | Registrar nova visita veterinária para um Pet com data e descrição válidas | `tests/ui/test_pets_visits_ui.py::test_ui_13_14_ct13_e_ct14_registrar_visita` | **Passed** |
| **CT-14** | `REQ-04` | Validar obrigatoriedade do campo `Description` na visita (`"must not be blank"`) | `tests/ui/test_pets_visits_ui.py::test_ui_13_14_ct13_e_ct14_registrar_visita` | **Passed** |
| **CT-15** | `REQ-01` | Editar dados cadastrais (cidade) de um proprietário existente | `tests/ui/test_owners_ui.py::test_ui_15_ct15_editar_cidade_owner` | **Passed** |

---

## 2. Rastreabilidade de Testes de Endpoints HTTP (`requests`)

**Arquivo de evidência:** `evidencias/relatorio-mvc.html` e `evidencias/log-mvc.txt`  
**Resumo da execução:** `4 passed` (4 testes executados)  
**Nota arquitetural:** Como o Spring PetClinic utilizado segue o padrão Spring Web MVC (`@Controller` / `@RequestMapping` em `/owners`) sem endpoints REST JSON dedicados (`@RestController`), os testes validam as requisições HTTP diretamente sobre as rotas de controle da aplicação.

| ID Automação | Requisito Relacionado | Operação HTTP / Rota | Script e Função Automatizada | Status / Resultado Real |
| :--- | :--- | :--- | :--- | :--- |
| **MVC-01** | `REQ-02` | `GET /owners` — Listagem de proprietários (HTTP `200` e corpo HTML válido) | `tests/mvc/test_owners_mvc.py::test_mvc_01_listar_owners` | **Passed** |
| **MVC-02 / MVC-03** | `REQ-01`, `REQ-02` | `POST /owners/new` + redirecionamento `GET /owners/{id}` — Criação e consulta | `tests/mvc/test_owners_mvc.py::test_mvc_02_criar_e_buscar_owner_por_id` | **Passed** |
| **MVC-04** | `REQ-01` | `POST /owners/{id}/edit` — Atualização de cidade do proprietário (tratando `;jsessionid`) | `tests/mvc/test_owners_mvc.py::test_mvc_04_atualizar_owner` | **Passed** |
| **MVC-05** | `REQ-02` (Negativo) | `GET /owners/99999999` — Consulta de ID inexistente (status de erro e resposta não vazia) | `tests/mvc/test_owners_mvc.py::test_mvc_05_cenario_erro_owner_inexistente` | **Passed** |

---

## 3. Rastreabilidade de Defeitos Mapeados

| ID Defeito | Caso de Teste | Requisito | Descrição do Comportamento | Tratamento na Automação |
| :--- | :--- | :--- | :--- | :--- |
| **BUG-001** | `CT-05` | `REQ-01` | O sistema permite cadastrar dois proprietários distintos com exatamente os mesmos dados (nome, sobrenome, endereço, cidade e telefone), sem exibir alerta ou bloquear a duplicidade. | Marcado com `@pytest.mark.xfail` em `test_ui_05_ct05_bug001_owner_duplicado`, mantendo a suíte íntegra e evidenciando o defeito no relatório HTML. |