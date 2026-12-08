## Automação de Testes — Spring PetClinic 

[![CI - Testes Automatizados](https://github.com/DDR26j/automacao-petclinic/actions/workflows/ci.yml/badge.svg)](https://github.com/DDR26j/automacao-petclinic/actions/workflows/ci.yml)

Suíte de testes funcionais automatizados (UI e HTTP) desenvolvida em Python (`pytest`, `Playwright` e `requests`) para validação do sistema **Spring PetClinic**, baseada no plano de testes manuais (`CT-01` a `CT-15`, requisitos `REQ-01` a `REQ-04` e defeito `BUG-001`).

## Estrutura do Projeto

Estão estruturados apenas pastas e arquivos essenciais para o trabalho ou contendo os resultados, arquivos e pastas que não são os resultados e foram gerados apenas para auxiliar foram omitidos (como por exemplo o pycache, pasta .venv, etc).

```

automacao-petclinic/
├── .github/
|   └── workflows/ 
|       └── ci.yml             # (Item Extra) Arquivo para o item extra Pipeline de CI/CD
├── evidencias/
|   ├── coverage-html/         # (Item Extra) Pasta com evidências em html (e outros tipos) sobre o item extra Cobertura de código (seus itens não serão listados devido sua grande quantidade)
|   ├── coverage-unit.txt      # (Item Extra) Evidência em txt sobre o item extra Cobertura de código
|   ├── log-mocks.txt          # (Item Extra) Evidência em txt sobre o item extra Mocks ou stubs
|   ├── log-modulos.txt        # (Item Extra) Evidência em txt sobre o item extra Testes de unidade
|   ├── log-mvc.txt            # Log de saída da execução de HTTP
|   ├── log-ui.txt             # Log de saída da execução de UI
│   ├── relatorio-mocks.html   # (Item Extra) Evidências em html sobre o item extra Mocks ou stubs
│   ├── relatorio-modulos.html # (Item Extra) Evidências em html sobre o item extra Testes de unidade
│   ├── relatorio-mvc.html     # Relatório HTML consolidado da suíte de HTTP
│   └── relatorio-ui.html      # Relatório HTML consolidado da suíte de UI
├── src/
|   ├── owner_payload.py       # (Item Extra) Validação do formulário de owner, item extra Testes de unidade
|   ├── url_parser.py          # (Item Extra) Extração de owner_id da URL, item extra Testes de unidade
|   └── visit_formatter.py     # (Item Extra) Validação de dados de visit, item extra Testes de unidade
├── tests/
│   ├── mvc/
│   │   └── test_owners_mvc.py # Testes automatizados de endpoints HTTP (/owners)
│   ├── ui/
│   │   ├── test_owners_ui.py  # Testes de interface para Proprietários (CT-01 a CT-09, CT-15)
│   │   └── test_pets_visits_ui.py # Testes de interface para Pets e Visitas (CT-10 a CT-14)
|   ├── unit/
|   |   ├── test_mocks_stub.py # (Item Extra) Teste utilizando stub, é importado uma função da pasta src, item extra Mocks ou stubs 
|   |   └── test_unit_modulos.py # (Item Extra) Implementação do teste de unidade, item extra Testes de unidade
│   └── conftest.py            # Fixtures compartilhadas (URLs base, sessão HTTP, navegador)
├── rastreabilidade.md         # Matriz de rastreabilidade Requisitos x Plano x Automação x Evidências
├── README.md                  # Documentação e instruções de execução
├── relatorio-qualidade.md     # (Item Extra) Relatório contendo métricas, defeitos e análises, item extra Relatório de qualidade
└── requisitos.txt             # Dependências Python do projeto

```

## Arquitetura e Descobertas na Aplicação

Durante a inspeção e execução contra o **Spring PetClinic** local (`http://localhost:8080`), foram observados e incorporados à automação os seguintes comportamentos reais do sistema:

* **Arquitetura Web MVC (`/owners`):** A versão utilizada da aplicação expõe controladores `@Controller` / `@RequestMapping` retornando respostas HTML e redirecionamentos (`302` -> `200`), sem endpoints REST JSON dedicados (`@RestController`). Dessa forma, a suíte de API valida diretamente as rotas HTTP da aplicação (`GET /owners`, `POST /owners/new`, `GET /owners/{id}`, `POST /owners/{id}/edit` e cenário de erro `GET /owners/99999999`), incluindo tratamento de URLs com `;jsessionid=...`. Por esse motivo os testes para API foram substituídos por testes para MVC, tendo em vista a natureza do sistema PetClinic que usa MVC e não uma API.

* **Defeito Mapeado (`BUG-001` / `CT-05`):** O sistema ainda permite o cadastro duplicado de proprietários com exatamente os mesmos dados. O teste `test_ui_05_ct05_bug001_owner_duplicado` está marcado com `@pytest.mark.xfail` para documentar formalmente o comportamento esperado versus o atual.

## Pré-requisitos

* **Java (JDK 17+)** para executar o Spring PetClinic localmente na porta `8080`.

* **Python 3.10+** (testado em Python `3.13.9`).

* **Spring PetClinic** (ter o Spring PetClinic instalado).

## Instalação e Configuração

1. Crie e ative o ambiente virtual Python na raiz do projeto:

   ```
   python -m venv .venv
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   
   ```

2. Instale as dependências e os navegadores do Playwright:

   ```
   .\.venv\Scripts\python.exe -m pip install -r requisitos.txt
   .\.venv\Scripts\python.exe -m playwright install chromium
   
   ```

3. Certifique-se de que o **Spring PetClinic** esteja em execução e acessível em `http://localhost:8080`.

## Como Executar os Testes e Gerar Evidências

Lembrando que o Petclinic precisa estar em execução para que os testes de UI e de MVC sejam realizados.

### 1. Suíte de Interface (UI — Playwright)

```
.\.venv\Scripts\python.exe -m pytest tests/ui -v --html=evidencias/relatorio-ui.html --self-contained-html | Tee-Object -FilePath evidencias/log-ui.txt

```

* **Resultado esperado:** `8 passed, 1 xfailed` (9 testes executados).

### 2. Suíte de Endpoints HTTP (Requests)

```
.\.venv\Scripts\python.exe -m pytest tests/mvc -v --html=evidencias/relatorio-mvc.html --self-contained-html | Tee-Object -FilePath evidencias/log-mvc.txt

```

* **Resultado esperado:** `4 passed` (4 testes executados).

### 3. Executar Todas as Suítes Juntas (incluindo os itens extras nesse caso)

```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m pytest -v

```

## Itens Extras

- **Relatório de qualidade:** disponível em `relatorio-qualidade.md`, contendo métricas consolidadas das execuções, defeitos encontrados com status e análise crítica.
- **Mocks ou stubs:** implementado e documentado em `tests/unit/test_mocks_stub.py`, utilizando stub (`monkeypatch`) para isolar a dependência externa de requisições HTTP (`Session.get`). Os resultados foram armazenados em `evidencias/log-mocks.txt` e em `evidencias/relatorio-mocks.html`. Executado com:

```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m pytest tests/unit/test_mocks_stub.py -v --html=evidencias/relatorio-mocks.html --self-contained-html | Tee-Object -FilePath evidencias/log-mocks.txt
```
- **Testes de unidade:** suíte em `pytest` em `tests/unit/test_unit_modulos.py` cobrindo 3 módulos (`src/url_parser.py`, `src/owner_payload.py` e `src/visit_formatter.py`). Os resultados foram armazenados em `evidencias/log-modulos.txt` e em `evidencias/relatorio-modulos.html`. Executado com:

```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m pytest tests/unit/test_unit_modulos.py -v --html=evidencias/relatorio-modulos.html --self-contained-html | Tee-Object -FilePath evidencias/log-modulos.txt
```
- **Cobertura de código:** relatório gerado com `coverage.py` sobre os módulos em `src/` (95% de cobertura total), salvo em `evidencias/coverage-unit.txt` e `evidencias/coverage-html/`. Executado com:

1. Executa a sessão de testes instrumentada pelo `coverage.py` sobre `src/`
```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m coverage run --source=src -m pytest tests/unit -v
```

2. Exibe a tabela com cobertura (`Cover`), linhas não cobertas (`Missing`), percentual total, além de outros dados
```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m coverage report -m
```

3. Salva os dados do coverage em html
```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m coverage html -d evidencias/coverage-html
```

4. Salva a tabela em txt
```
$env:PYTHONPATH="."; .\.venv\Scripts\python.exe -m coverage report -m | Tee-Object -FilePath evidencias/coverage-unit.txt
```
- **Pipeline de CI/CD:** workflow configurado em `.github/workflows/ci.yml` com execução em `push` e `pull_request` e badge de status no `README.md`.
