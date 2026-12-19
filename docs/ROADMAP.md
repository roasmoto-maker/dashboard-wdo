# Roadmap de desenvolvimento — Dashboard WDO

**Data base:** 2026-12-19. Este arquivo descreve intenções, não funcionalidades necessariamente implantadas. Consulte [CHECKPOINT_ATUAL.md](CHECKPOINT_ATUAL.md).

## Concluído / preservar

- [x] Página Operações: funcionalidades testadas e aceitas.
- [x] Página Estratégias: catálogo, filtros, estatísticas, imagens, Drive, anotações, vínculo com trades, layout compacto e auditoria final aprovada.
- [x] Estrutura de documentação, handoff e procedimentos de implantação e recuperação criada.
- [x] Análises base: filtros globais, quatro KPIs e tabelas Setup/Direção validados manualmente pelo usuário.
- [x] Calendário V1 e Comparar V2 implementados em branches de validação; sintaxe/fixtures e verificações incrementais no preview passaram. Aceite visual integral ainda pendente.

## Agora — Análises

- [x] Filtros de Conta/Período, quatro KPIs e tabelas por Setup/Direção validados manualmente pelo usuário.
- [ ] **P0:** validar visualmente Comparar V2 em preview local da branch `codex/analises-comparar-v1` (desktop e viewport estreito); conferir filtros independentes, snapshot, até cinco grupos, tabela, gráfico e distribuição.
- [ ] **P0:** completar matriz de testes de Conta/Período herdados e próprios, filtros avançados, grupos vazios, resultado zero/inválido, séries com datas diferentes e distribuição categórica.
- [ ] **P1:** fazer regressão funcional completa de Operações, Estratégias, Calendário V1 e Análises base após o aceite visual; sem gravações em produção.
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
