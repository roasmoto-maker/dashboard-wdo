# Roadmap de desenvolvimento — Dashboard WDO

**Data base:** 2026-12-19. Este arquivo descreve intenções, não funcionalidades necessariamente implantadas. Consulte [CHECKPOINT_ATUAL.md](CHECKPOINT_ATUAL.md).

## Concluído / preservar

- [x] Página Operações: funcionalidades testadas e aceitas.
- [x] Página Estratégias: catálogo, filtros, estatísticas, imagens, Drive, anotações, vínculo com trades, layout compacto e auditoria final aprovada.
- [x] Estrutura de documentação, handoff e procedimentos de implantação e recuperação criada.
- [x] Análises base: filtros globais, quatro KPIs e tabelas Setup/Direção validados manualmente pelo usuário.
- [x] Calendário V1 validado pelo usuário no preview: visão anual, navegação e detalhe diário.
- [x] Comparar V2 validado pelo usuário: seletores, períodos, independência dos grupos, até cinco grupos, cinco resoluções responsivas, regressão das páginas e quatro retestes corretivos.
- [ ] Revisão detalhada, linha a linha, das métricas da tabela e das variantes gráficas antes do merge.

## Agora — Análises

- [ ] **PR #10 aberto:** revisar diff e checks do [Calendário V1 + Comparar V2](https://github.com/roasmoto-maker/dashboard-wdo/pull/10); não fazer merge até concluir a auditoria detalhada da tabela e gráficos e receber autorização explícita.

- [x] Filtros de Conta/Período, quatro KPIs e tabelas por Setup/Direção validados manualmente pelo usuário.
- [x] Validar visualmente os seletores, períodos, filtros independentes e até cinco grupos no preview local.
- [x] Validar responsividade em 1440×900, 1024×768, 768×1024, 390×844 e 360×800.
- [x] Regressão manual aprovada pelo usuário: Operações, Estratégias, Desempenho, Calendário, Comparar, Contas e navegação.
- [x] Retestar os quatro achados corretivos da auditoria técnica.
- [ ] **P0 antes do merge:** concluir auditoria detalhada de todas as linhas da tabela comparativa e de todas as variantes dos gráficos.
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
