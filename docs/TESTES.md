# Registro de testes — Dashboard WDO

**Atualizado em 2026-12-19.** As categorias não são intercambiáveis:
- `APROVADO_USUARIO`: teste funcional confirmado na interface pelo proprietário.
- `TESTADO_CODIGO`: análise estática, sintaxe ou cenário simulado; não prova implantação real.
- `PENDENTE_UI`: existe código, falta teste no navegador.
- `PENDENTE_BACKEND`: cópia/implantação do servidor ainda não comparada.

| Componente | Estado | Evidência e limite |
| --- | --- | --- |
| Operações (edição, edição em massa, CSV e integração) | APROVADO_USUARIO | Validação em conversa anterior; manter regressão quando mudar integração. |
| Estratégias: cadastro, regras, vídeo, Cards/Tabela e filtros | APROVADO_USUARIO | Sete etapas auditadas; testes finais de filtros e indicadores aprovados em 19/12. |
| Estratégias: imagem e anotações locais | APROVADO_USUARIO | Salvamento e readback confirmados pelo usuário. |
| Estratégias: Google Drive | APROVADO_USUARIO | Imagem recuperada em janela anônima, fora do navegador original. |
| Estratégias: conexões e status em massa | APROVADO_USUARIO | Operações de teste do usuário; no futuro, usar somente registros fictícios. |
| Estratégias: visualizador vinculado de trade | APROVADO_USUARIO | Abrir/voltar sem perder contexto; modo de leitura incorporado ao código. |
| Estratégias: layout compacto Opção 1 | APROVADO_USUARIO | Print e confirmação após commit `5052760`. |
| Análises: filtros, KPI, tabelas Setup e Direção | APROVADO_USUARIO | Código base em `dae630340339b0585ae4d3431c84bdf48485e0b7`; validação manual registrada abaixo. |
| Análises: aparência e interação reais | APROVADO_USUARIO | Validação manual concluída com sucesso: contas (Todas, Conta Real WDO, Simulador B3), períodos (7/30/90 dias, todo o período, personalizado), limpar filtros, quatro KPIs e tabelas por Setup/Direção. |
| Análises: Visão Geral V1 | TESTADO_CODIGO | Branch `codex/analises-visao-geral-v1`; regressão por fixture e navegador local concluídas. Validação visual final pelo usuário pendente. |
| Código.gs v1.8 fiel ao repositório privado | PENDENTE_BACKEND | Repositório privado existe, cópia efetiva do Apps Script pendente. |
| Recuperação total após perda de dados/conta | PENDENTE_BACKEND | Teste de restauração em ambiente isolado ainda não realizado. |

## Teste orientado atual — Análises

1. [ ] Atualizar a aplicação e abrir Análises.
2. [ ] Conferir Operações, Acerto, Resultado acumulado e Expectância por trade.
3. [ ] Alterar Conta, Período, Datas personalizadas; conferir mudanças sem recarregar o Diário.
4. [ ] Clicar em Limpar filtros; confirmar estado padrão sem alterar dados.
5. [ ] Conferir a soma das linhas por Setup e por Direção e a classificação de ganhos, perdas e empates.
6. [ ] Registrar screenshot, data, filtro aplicado e resultado observado (sem dados pessoais em Git público).
7. [ ] Marcar como APROVADO_USUARIO somente após resposta explícita.

## Cenário de regressão histórica (não é dado atual)

A estratégia Rompimento de Range com Fluxo foi validada historicamente com 5 operações, 4 ganhos, 1 perda e resultado de R$ 420. Esses valores só são úteis como fixture se o mesmo conjunto de trades estiver presente. Não tratar como resultado de produção atual.

## Como registrar um novo teste

- Data / página:
- Commit do código testado:
- Publicação verificada? (GitHub Pages / Apps Script):
- Conta e período (usar descrições genéricas; **sem registros pessoais**):
- Passos e resultado esperado:
- Resultado observado e captura privada:
- Estado: APROVADO_USUARIO, TESTADO_CODIGO, PENDENTE_UI ou FALHA:
- Follow-up/correção/commit:

## Regressão da Visão Geral V1 (branch `codex/analises-visao-geral-v1`)

- **Passou — regras de resultado:** fixture contemplou resultado positivo, negativo, zero, inválido/vazio e conjunto sem operações; zero integra os resultados válidos, inválidos ficam separados. Taxa = vencedoras / resultados válidos × 100.
- **Passou — métricas e séries:** P&L, fator de lucro, médias, best/worst, expectativa, drawdown, agrupamentos diário/mensal e ordenação cronológica.
- **Passou — navegador local:** com Todas as Contas + Todo o período, a Visão Geral exibiu 19 operações, 8 vencedoras, 9 perdedoras, 2 zeradas, taxa de 42,1% e nenhum resultado inválido; painel de datas personalizadas ficou oculto.
- **Passou — regressão de páginas:** Análises original exibiu resumo e tabelas por setup/direção; Operações e Estratégias abriram normalmente. A validação da nova área ocorreu no preview local, sem alterar produção.
- **Pendente:** validação visual final pelo usuário. O GitHub Pages de `main` não representa a branch e não foi publicado.
