## 2026-12-19 — Aceite funcional final do Calendário V1

- O usuário encerrou e aprovou a validação funcional do Calendário V1 no preview local.
- Confirmados: popup diário; Limpar filtros; navegação anual; ano sem operações; fevereiro de 2028 com 29 dias e alinhamento correto; separação dos resultados por Conta.
- Os filtros de período já haviam sido testados pelo usuário e foram confirmados como funcionando corretamente.
- Atualizados `docs/TESTES.md`, `docs/CHECKPOINT_ATUAL.md`, `docs/CHECKPOINT_ATUAL.json` e `docs/ROADMAP.md` na branch do PR #10.
- **Sem alteração de código, Apps Script ou Google Sheets; sem merge, publicação ou implantação.** O PR #10 permanece aberto porque o reteste visual pós-correções do Comparar V2 ainda está pendente.

## 2026-12-19 — Diferenças individuais por grupo na tabela comparativa

- A tabela agora exibe, ao lado de cada grupo, sua própria diferença em relação ao grupo de referência; deixa de existir uma única diferença ambígua para vários grupos.
- Teste isolado com três grupos confirmou diferenças distintas de R$ -100 e R$ -150 e traço para a referência.
- Commit de código na branch codex/analises-comparar-v1: 3ead8f4aff7efdf72d64fe17d9298f3e862bd5e6. PR #10 continua aberto; sem merge ou publicação.

## 2026-12-19 — Estados vazios dos gráficos temporais

- Os gráficos sem operações datadas agora informam explicitamente quantas operações ficaram fora da série; drawdown sem amostras completas explica a exigência de resultados válidos e horários únicos.
- Commit de código na branch codex/analises-comparar-v1: b922411e40f3c87be40db67d79fac5703ddeb58b. Scripts inline compilados e estados vazios simulados.

## 2026-12-19 — Auditoria detalhada e correções adicionais do Comparar V2

- Revisadas as 45 métricas únicas da tabela, 12 opções de gráficos e 10 campos de distribuição; a duplicidade entre resultado médio e expectativa por trade foi removida.
- Corrigidos drawdown/sequências com resultados inválidos ou timestamps duplicados, métricas sem amostras, avaliação zero/não avaliada, fator de lucro infinito, deltas por grupo, pontos percentuais, barras negativas e drawdown temporal por operação.
- Corrigidos o status duplicado do calendário, o snapshot para detectar alterações nos trades, a limpeza de critérios incompatíveis ao trocar campo e a consistência das janelas móveis.
- Commits de código na branch codex/analises-comparar-v1: c28e5c10aa5d36945cc6714e5eb65d2e75284bf1 e f2bf7e92c18e89f719fad49dda08f1d39cb99651.
- **TESTADO_CODIGO:** scripts inline compilados, IDs estáticos únicos, fixtures matemáticas e simulações de barras negativas/drawdown aprovadas. **PENDENTE_UI:** reteste visual do preview atualizado pelo usuário.
- PR #10 continua aberto; nenhuma alteração em main, merge, publicação, Apps Script ou Google Sheets.

## 2026-12-19 — Ajuste do validador documental no PR #10

- A primeira execução do workflow `Verificar continuidade documental` falhou porque o `verified_code_commit` registrado no checkpoint JSON não estava repetido no Markdown.
- Incluída no `CHECKPOINT_ATUAL.md` a referência explícita ao baseline funcional `dae630340339b0585ae4d3431c84bdf48485e0b7`, mantendo o JSON e o código sem alteração.
- **Nova execução aprovada:** o workflow `Verificar continuidade documental` passou no PR #10 após o ajuste (run [50514844587](https://github.com/roasmoto-maker/dashboard-wdo/actions/runs/50514844587)); nenhum merge ou deploy.

## 2026-12-19 — PR #10 aberto para revisão

- Aberto [PR #10 — Análises: Calendário V1 e Comparar V2](https://github.com/roasmoto-maker/dashboard-wdo/pull/10), de `codex/analises-comparar-v1` para `main`.
- Estado inicial: aberto, não mesclado; GitHub reportou a branch como mergeable após atualizar o estado do PR.
- A auditoria detalhada linha a linha da tabela e das variantes dos gráficos permanece pendente antes do merge.
- Nenhuma alteração na `main`, publicação ou implantação de produção.

## 2026-12-19 — Aceite do usuário e preparação do PR Comparar V2

- O usuário confirmou os quatro retestes corretivos: drawdown/sequências indisponíveis com cronologia incompleta; Fator de Lucro corretamente mapeado e formatado no gráfico de barras; cores estáveis por grupo; saldo indisponível quando não há resultados numéricos válidos.
- Aprovados pelo usuário: seletores compactos, períodos, independência dos filtros, até cinco grupos, cinco resoluções responsivas e regressão manual de Operações, Estratégias, Análises/Desempenho, Calendário, Comparar, Contas e navegação.
- Correções de código: `0428d750902d4e0d2cca3430cdd63d213863549f`. Sem alterações de backend ou escrita na planilha.
- **Pendente antes do merge:** auditoria exaustiva linha a linha das métricas da tabela e das variantes dos gráficos. PR para revisão não equivale a aprovação de merge.

## 2026-12-19 — Auditoria técnica e correções do Comparar V2

- Corrigidos: métricas de drawdown/sequências indisponíveis quando a cronologia não é completa; mapeamento e formatação do fator de lucro no gráfico de barras; preservação da cor por identidade do grupo; saldo líquido nulo quando não há resultados numéricos válidos.
- Commit: `0428d750902d4e0d2cca3430cdd63d213863549f` na branch `codex/analises-comparar-v1`.
- **Retestes corretivos:** usuário confirmou aprovação no preview local em 2026-12-19. Sem merge, alteração de `main` ou publicação.

## 2026-12-19 — Comparar V2 em Análises (branch de validação)

- Implementada na branch `codex/analises-comparar-v1`, baseada na branch do Calendário V1; sem alteração da `main`, merge, PR, GitHub Pages ou produção.
- Compara de 2 a 5 grupos. Cada grupo tem nome/cor, Ativo, Setup e Direção multisseleção, Conta herdada ou própria, Período herdado ou datas próprias, e filtros avançados para os campos existentes. Tags não são exibidas por não existir fonte.
- A execução ocorre somente ao pressionar **Comparar grupos**. Alterações preservam a última execução e marcam o snapshot como desatualizado.
- Tabela por categorias para resultados, quantidade/assertividade, risco, sequências, duração, volume, gestão e avaliação. Gráficos oferecem séries temporais e barras; distribuição compara categorias dos campos reais. Usa dados carregados, sem gravar na planilha.
- Fórmulas: resultado líquido é soma dos resultados numéricos; zero é válido/empate; inválidos permanecem na contagem e não entram no P&L; taxa = vencedoras/resultados válidos; fator de lucro = lucro bruto/prejuízo bruto absoluto; expectativa = resultado líquido/resultados válidos. Drawdown se refere ao acumulado dos resultados, não a patrimônio.
- **Verificado:** script sintático, fixture matemática com sinais, zero e inválido; preview local confirmou 2–5 grupos, bloqueio do sexto, snapshot obsoleto, tabela, expansão de gráficos e alternância para barras, controles de filtros avançados. Regressão visual básica de Análises existente, Calendário, Operações e Estratégias.
- **Pendente:** validação visual/funcional completa do usuário e cobertura de todas as combinações. Sem testes de escrita ou implantação. As capturas Path Trader listadas na especificação não acompanharam o arquivo de texto; identidade baseada em Estratégias do Dashboard.
- **Sem custos, retorno sobre capital ou Tags.** Campos sem amostra/base suficiente exibem `—`.

# Histórico de alterações — Dashboard WDO

## 2026-12-19 — Calendário V1 em Análises (branch de validação)

- Criada a aba interna Calendário anual na branch `codex/analises-calendario-v1`, iniciada do HEAD de `main` `3c3553d059760f87667903d4ab6664a530d43a3d`.
- Renderiza os 12 meses; calcula resultados por dia com os helpers compartilhados `diaryFilterNumber()`, `diaryClassification()` e `tradeDateParts()`; aplica Conta e ignora Período global.
- Resultado inválido não entra no P&L e continua na contagem de operações do dia; dia sem resultados válidos é indicado separadamente de empate/zero. Clique no dia mostra resumo; abrir operações do dia fica para etapa futura.
- Sintaxe e fixtures dos estados de ano, Conta, resultados inválidos/zero, múltiplos trades e datas America/Sao_Paulo passaram. Validação visual final pendente; sem merge ou publicação.
- A Visão Geral V1 continua em branch separada e não foi incluída nem copiada nesta implementação.


Este arquivo registra **mudanças relevantes e suas verificações**. Consulte o histórico completo de commits para detalhes e faça sempre a ligação entre commit e versão implantada.

## 2026-12-19 — Convenção de aviso laranja para fontes do Projeto

- Definida uma sinalização obrigatória **🟧 LARANJA — AÇÃO DO USUÁRIO: ATUALIZAR FONTE DO PROJETO** toda vez que for necessário atualizar o arquivo de referência anexado ao Projeto ChatGPT.
- Atualizados protocolo oficial, central de continuidade e cópia portátil `Dashboard_WDO_Continuidade_2026-12-19.md`.
- Aviso em Markdown usa marcador laranja e negrito, porque a cor tipográfica não é garantida.
- Nenhum código de interface, Apps Script ou dado operacional foi alterado.

## 2026-12-19 — Arquitetura híbrida de continuidade (checkpoint estruturado)

- Aproveitados os documentos existentes; criada [central de continuidade](CONTINUIDADE.md), checkpoint Markdown/JSON, registro de testes, roadmap e protocolo de novos chats.
- Registrado baseline do frontend aprovado até o início de Análises: `dae630340339b0585ae4d3431c84bdf48485e0b7` (commit de código; commits documentais posteriores não alteram a UI).
- Criada cópia **privada** do checkpoint no Google Drive; a documentação do GitHub permanece fonte primária.
- Diferenciados: aprovação do usuário em Operações/Estratégias, testes simulados da primeira implementação de Análises e pendência de validação no navegador.
- **Pendente:** cópia fiel verificada do backend v1.8 no GitHub privado, inventário privado da implantação e rotina de backup/restauração comprovada.
- Esta entrega **não altera o `index.html`, o Apps Script ou o Google Sheets**.

## 2026-12-19 — Documentação de continuidade (inicial)

- Criado `README.md` com ponto de entrada do projeto.
- Criados `docs/PROJECT_HANDOFF.md`, `docs/ARQUITETURA.md`, `docs/CHANGELOG.md`, `docs/IMPLANTACAO.md` e `docs/RECUPERACAO.md`.
- Manual operacional passo a passo criado em Google Docs privado; exportação offline e backup externo continuam como ações do proprietário.
- **Atualização (19/12/2026):** repositório `dashboard-wdo-interno` criado com visibilidade privada e acesso do conector verificado. Adicionados README, checklist de recebimento, CHANGELOG e `.gitignore` no privado. **Ainda pendente:** copiar com segurança `Código.gs` real (v1.8 informada) e `appsscript.json`; registrar inventário privado de implantações, realizar backups e testar restauração.

## 2026-12-19 — Início da evolução de Análises

- Base da página Análises revista para utilizar `getFilteredTrades()` e `strategyMetrics()`.
- Adicionados seleção de conta, período, calendário personalizado e limpar filtros na página.
- Incluídas tabelas comparativas por Setup e Direção.
- Implementação no GitHub: commit `dae630340339b0585ae4d3431c84bdf48485e0b7`.
- **Validação de usuário:** ainda pendente. Não declarar página Análises finalizada.

## 2026-12-19 — Estratégias concluída

- Página Estratégias e sua integração com Operações aprovadas pelo usuário, incluindo catálogo Sheets, filtros, indicadores, imagens, Google Drive, anotações, conexões e visualização de trades.
- Última reorganização compacta de filtros e indicadores: commit `5052760024c69023d0609d2f496e0cd83df8ff23`.
- Usuário confirmou visual e testes finais; considerar Estratégias encerrada na versão atual.
- Backend Apps Script v1.8 relatado como implantado e utilizado, mas ainda **sem espelhamento verificado no Git**.

## Modelo para próximos registros

```text
DATA:
PÁGINA/COMPONENTE:
OBJETIVO:
MUDANÇA:
REPOSITÓRIO E COMMIT:
BACKEND / DEPLOYMENT ID OU VERSÃO (se houver; nunca segredo):
TESTES AUTOMATIZADOS:
TESTE REAL DO USUÁRIO:
BACKUP ATUALIZADO:
PENDÊNCIAS:
```

**Regra:** toda mudança de comportamento deve atualizar este arquivo no mesmo ciclo. Se o código for alterado mas a publicação ainda não tiver sido validada, declarar isso explicitamente.
