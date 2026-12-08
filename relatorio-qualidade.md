# Relatório de Qualidade — Spring PetClinic (item extra)

## 1. Métricas Consolidadas de Execução
- **Suíte de Interface (UI — Playwright + pytest):** 9 testes executados (`8 Passed`, `1 XFailed`, `0 Failed`), cobrindo cadastro e edição de *Owners*, validação de campos obrigatórios e telefone, busca de *Owners*, datas de nascimento de *Pets* e registo/validação de *Visits*.
- **Suíte de Requisições HTTP / MVC (requests + pytest):** 4 testes executados (`4 Passed`, `0 Failed`), cobrindo listagem (`GET /owners`), criação (`POST /owners/new`), atualização (`POST /owners/{id}/edit`) e cenário de erro em rota/recurso inexistente.
- **Evidências geradas:** relatórios HTML e logs de console guardados em `evidencias/`.

## 2. Defeitos Encontrados e Status de Correção
- **BUG-001 — Cadastro duplicado de Owner permitido:** o sistema aceita cadastrar repetidamente um *Owner* com os mesmos dados sem bloquear nem alertar duplicidade. **Status:** aberto no sistema sob teste; documentado e coberto na suíte de UI com `xfail` (`test_ui_05_ct05_bug001_owner_duplicado`).
- **Regras de validação:**
  - Campos obrigatórios vazios exibem `"must not be blank"`.
  - Telefone inválido exibe `"Telephone must be a 10-digit number"`.
  - Visitas com data no passado não são registadas como visita válida, enquanto datas válidas/futuras com descrição preenchida são aceites.

- **Redirecionamentos HTTP com `;jsessionid=...` e ausência de endpoints REST JSON:** a aplicação opera no modelo MVC com rotas HTML (`/owners`) e anexa `;jsessionid=...` em redirecionamentos. **Status:** tratado na suíte HTTP com extração do ID numérico via expressão regular e envio de dados de formulário. Por esse motivo foi feito o teste no MVC e não na API, visto que o projeto não opera por API.

## 3. Análise Crítica
- **Pontos fortes:** a automação cobre fluxos essenciais de negócio de ponta a ponta e envia requisições HTTP de forma independente e reproduzível, com asserções claras e cenários negativos.
- **Limitações e riscos:** a ausência de bloqueio para registos duplicados (`BUG-001`) pode gerar inconsistência cadastral na base de dados; além disso, como os testes criam dados dinâmicos durante a execução, o ambiente local acumula registos de teste se a base não for reiniciada periodicamente.