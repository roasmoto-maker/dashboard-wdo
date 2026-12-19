# Histórico de alterações — Dashboard WDO

Este arquivo registra **mudanças relevantes e suas verificações**. Consulte o histórico completo de commits para detalhes e faça sempre a ligação entre commit e versão implantada.

## 2026-12-19 — Revisão final da Visão Geral V1 em Análises (branch de revisão)

- Confirmada a classificação do filtro Todas as Contas + Todo o período: 19 operações, sendo 8 vencedoras, 9 perdedoras, 2 zeradas e 0 resultados inválidos.
- Taxa de acerto: vencedoras / resultados numéricos válidos × 100; para esses registros: 8 / 19 × 100 = 42,1%. Zero integra o denominador válido; resultado vazio/não numérico não é contado como zero.
- A Visão Geral apresenta card de operações zeradas quando aplicável e nota discreta para inválidos; as séries diária/acumulada usam datas reais com trades em ordem cronológica, e o acumulado não representa patrimônio absoluto.
- Regressão por fixtures e navegador local passou; Análises original, Operações e Estratégias abriram normalmente. O bloco de datas personalizadas ficou oculto em Todo o período; o comportamento em Período personalizado já havia sido validado.
- Documentação TESTES e checkpoints atualizada com estado técnico concluído e validação visual final do usuário pendente. PR #9 permanece em rascunho; sem merge, publicação ou implantação.

## 2026-12-19 — Visão Geral V1 em Análises (branch de revisão)

- Criada área interna com resultados mensais, métricas essenciais e gráficos de resultado acumulado e diário; rótulo esclarece que acumulado não é patrimônio absoluto.
- Implementada camada de análise que usa resultados válidos como denominador, distingue melhor trade vencedor e pior trade perdedor, representa fator de lucro indefinido sem perdas e aceita `Avaliação do Trade` com fallback ao nome legado `Avaliação`.
- Preservados filtros, KPIs e tabelas aprovados; Operações/Estratégias seguem os fluxos existentes.
- Regressão de fixture e inspeção estática passaram; validação visual da nova área pendente. Branch `codex/analises-visao-geral-v1`; sem merge ou implantação.

## 2026-12-19 — Validação manual de Análises

- Usuário aprovou no navegador filtros de Conta (Todas, Conta Real WDO, Simulador B3) e Período (7/30/90 dias, todo o período e personalizado), botão Limpar filtros, atualização dos quatro KPIs e tabelas por Setup e Direção.
- Registrado também em `TESTES.md` e `CHECKPOINT_ATUAL.md` / `.json`.
- Próxima etapa: Visão Geral V1 na branch `codex/`, com regressão antes da validação do usuário; sem merge ou implantação.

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
