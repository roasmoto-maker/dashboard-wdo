# Roadmap de desenvolvimento — Dashboard WDO

**Data base:** 2026-12-19. Este arquivo descreve intenções, não funcionalidades necessariamente implantadas. Consulte [CHECKPOINT_ATUAL.md](CHECKPOINT_ATUAL.md).

## Concluído / preservar

- [x] Página Operações: funcionalidades testadas e aceitas.
- [x] Página Estratégias: catálogo, filtros, estatísticas, imagens, Drive, anotações, vínculo com trades, layout compacto e auditoria final aprovada.
- [x] Estrutura de documentação, handoff e procedimentos de implantação e recuperação criada.
- [x] Análises base: filtros globais, quatro KPIs e tabelas Setup/Direção validados manualmente pelo usuário.
- [x] Calendário V1 encerrado funcionalmente e aprovado no preview: visão anual/12 meses, popup diário, filtros de Conta e Período, Limpar filtros, navegação anual, ano sem operações e ano bissexto.
- [x] Comparar V2: seletores, períodos, independência dos grupos, até cinco grupos, cinco resoluções responsivas, regressão e quatro retestes corretivos aprovados pelo usuário antes da auditoria adicional.
- [x] Auditoria estática detalhada do Comparar V2: 45 métricas únicas, 12 opções de gráficos e 10 campos de distribuição; correções de cálculo e visualização aplicadas na branch do PR #10.
- [ ] Reteste visual no preview atualizado das correções adicionais do Comparar V2 antes do merge.

## Agora — Análises

- [ ] **PR #10 aberto:** Calendário V1 funcionalmente aprovado; concluir reteste visual pós-correções do Comparar V2, revisar diff/checks/comentários/conflitos e só então solicitar decisão de merge. Não fazer merge sem autorização explícita.

- [x] Filtros de Conta/Período, quatro KPIs e tabelas por Setup/Direção validados manualmente pelo usuário.
- [x] Validar visualmente os seletores, períodos, filtros independentes e até cinco grupos no preview local.
- [x] Validar responsividade em 1440×900, 1024×768, 768×1024, 390×844 e 360×800.
- [x] Regressão manual aprovada pelo usuário: Operações, Estratégias, Desempenho, Calendário, Comparar, Contas e navegação.
- [x] Retestar os quatro achados corretivos da auditoria técnica.
- [x] **P0 — código:** revisão estática das 45 métricas, 12 opções de gráficos e 10 campos de distribuição; correções aplicadas e fixtures isoladas aprovadas.
- [ ] **P0 — interface do Comparar V2:** retestar no preview as correções de métricas sem amostra, notas 0, diferenças por grupo, barras negativas, drawdown por operação, operações sem data e estados de filtros. Aguardar confirmação do usuário antes de considerar o PR pronto para merge.
- [ ] **P2:** avaliar integração futura para abrir operações do dia no Calendário.
- [ ] A Visão Geral V1 permanece separada no PR #9 e fora desta branch.

## Continuidade técnica / contingência

- [ ] **P0:** completar repositório privado com arquivos reais e saneados `Codigo.gs` e `appsscript.json`.
- [ ] **P0:** criar inventário privado da versão implantada, hashes e procedimentos de rollback.
- [ ] **P1:** confirmar backups externos da planilha e das imagens.
- [ ] **P1:** testar recuperação de dados em cópia isolada (sem tocar produção).
- [ ] **P1:** após cada implantação aprovada, atualizar checkpoint Markdown/JSON, testes, roadmap e changelog.
- [ ] **P2:** automatizar **verificação** do formato e da atualização dos checkpoints no GitHub. Nenhum mecanismo de atualização automática foi configurado ainda.

## Páginas futuras

Histórico Diário, Visão Geral, Documentos, Rotina, Contas, Insights, Financeiro, Risco e Meta, Notícias: programar revisão individual com o usuário. Presença no menu não é sinônimo de conclusão funcional.

## Regras

Não alterar aba já aprovada sem motivo técnico confirmado. Não implantar backend só por atualizar frontend. Priorizar mudanças incrementais, sempre com teste, readback e registro em checkpoint.


## Encerramento funcional — Calendário V1

- [x] Testes 14–19 confirmados pelo usuário: popup diário, Limpar filtros, navegação anual, ano sem operações, ano bissexto 2028 e isolamento por Conta.
- [x] O usuário confirmou previamente os períodos disponíveis como funcionando corretamente.
- [x] Calendário V1 encerrado funcionalmente no preview local; sem escrita no Sheets, alteração do Apps Script, merge ou publicação.
- [ ] A integração para abrir Operações a partir do dia permanece como melhoria futura, fora do escopo V1.
