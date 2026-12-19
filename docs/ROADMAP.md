# Roadmap de desenvolvimento — Dashboard WDO

**Data base:** 2026-12-19. Este arquivo descreve intenções, não funcionalidades necessariamente implantadas. Consulte [CHECKPOINT_ATUAL.md](CHECKPOINT_ATUAL.md).

## Concluído / preservar

- [x] Página Operações: funcionalidades testadas e aceitas.
- [x] Página Estratégias: catálogo, filtros, estatísticas, imagens, Drive, anotações, vínculo com trades, layout compacto e auditoria final aprovada.
- [x] Estrutura de documentação, handoff e procedimentos de implantação e recuperação criada.
- [x] Base inicial da página Análises desenvolvida no código (ainda não aprovada na UI).

## Agora — Análises

- [x] Filtros de Conta/Período, quatro KPIs e tabelas por Setup/Direção validados manualmente pelo usuário.
- [ ] **P0:** validar visualmente Calendário V1 em preview local na branch `codex/analises-calendario-v1` (desktop e viewport estreito).
- [ ] **P0:** validar ano anterior/próximo, Conta, independência do Período global, dias vazios/positivos/negativos/zero/inválidos e detalhe ao selecionar dia.
- [ ] **P1:** preservar Operações/Estratégias e a Análises existente na regressão final; sem gravações em produção.
- [ ] **P2:** avaliar com o usuário se abrir Operações por dia é seguro e necessário; clique atual mostra resumo e mantém atributos estruturados para futura ligação.
- [ ] A Visão Geral V1 permanece em branch separada (PR #9) e não é dependência nem parte deste escopo.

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
