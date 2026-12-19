# Checkpoint de continuidade — Dashboard WDO

**Checkpoint:** WDO-2026-12-19-ANALISES-CALENDARIO-V1  
**Data de referência:** 2026-12-19 (America/Sao_Paulo)  
**Estado:** Calendário V1 implementado em branch a partir de `main`; testes de sintaxe e fixtures passaram; validação visual no navegador e aceite do usuário pendentes  
**Base de `main` conferida:** `3c3553d059760f87667903d4ab6664a530d43a3d`  
**Commit funcional do Calendário V1:** `e208703de505a1ea7b9ed8463bfb90c89436ba6f`  
**Diretório de continuidade:** [CONTINUIDADE.md](CONTINUIDADE.md)

> O commit indicado registra o código no momento deste checkpoint. Commits posteriores **apenas de documentação** não representam nova versão funcional do Dashboard. Em novo chat, ler o HEAD de `main` e distinguir código, documentação e publicação no GitHub Pages.

## Resumo executivo

- **Operações:** concluída anteriormente e aprovada pelo usuário; preservar importação CSV, edição, edição em massa, proteção de registros e integração com Sheets.
- **Estratégias:** **concluída / auditoria aprovada pelo usuário em 2026-12-19**. Interface compacta escolhida (Opção 1) aprovada; filtros de Conta/Período/Status/Busca/Ordenação, calendário, Cards/Tabela, indicadores, ações, operações vinculadas, imagens anotadas e salvamento/recuperação no Drive funcionaram nos testes reportados.
- **Análises existente:** filtros, quatro KPIs e tabelas por Setup/Direção foram validados manualmente pelo usuário. **Calendário V1:** implementado em `codex/analises-calendario-v1`, partindo da `main`; passou em sintaxe e fixtures, aguardando validação visual. A Visão Geral V1 permanece somente na `codex/analises-visao-geral-v1` / PR #9 e não foi incluída nem usada como base. Reutiliza os helpers compartilhados já presentes na `main`.
- **Outras páginas:** presentes no `index.html`, mas sem encerramento formal nesta fase. Não extrapolar a aprovação de Estratégias.

## Arquitetura realmente utilizada

- Frontend: um `index.html` publicado em GitHub Pages, projeto `roasmoto-maker/dashboard-wdo`, branch `main`; tema escuro, responsivo.
- Backend: Google Apps Script Web App. Usuário informou ter implantado `Código.gs` v1.8, e executou com êxito `setupStrategyImageDrive`. **Não há comparação verificada entre o arquivo implantado e o repositório privado.**
- Dados: Google Sheets privado `Diario_WDO_Scalper`, abas `Trades` (21 colunas) e `Estratégias` (ID, Nome, Status, Dados JSON). Não registrar linhas pessoais nem IDs de planilha no GitHub público.
- Imagens: Google Drive privado, metadados `imageRefs` no catálogo, cache local no navegador; upload pelo botão Salvar no Drive, recuperação pelo botão Carregar do Drive. Remover cópia local não deve apagar ou recuperar automaticamente versão remota contra a escolha do usuário.
- Sessão: token de Estratégias; opção `Manter conectado neste dispositivo` opt-in, com remoção ao desconectar. Script Properties: `WDO_STRATEGY_TOKEN` e `WDO_STRATEGY_IMAGE_FOLDER_ID` — **nomes somente**.
- Importar setups do diário: **desativado por decisão expressa do usuário**.

## Evidências e cuidado com status

**Aprovado pelo usuário:** Operações; Estratégias, incluindo visual compacto e 4 testes finais dos filtros/indicadores; recuperação da imagem no Drive em janela anônima; persistência de ações no catálogo.  
**Aprovado pelo usuário:** Análises existente, filtros e tabelas de Setup/Direção. **Calendário V1 nesta branch:** testes de fixture e sintaxe passaram; validação visual final pendente.  
**Ainda não verificado:** publicação visível da nova Análises em todos os navegadores; integração do `Código.gs` real com um repositório privado; procedimento completo de restauração de backup; atualização automática garantida dos checkpoints.

## Próxima atividade EXATA

**Validar visualmente o Calendário V1 em preview local da branch `codex/analises-calendario-v1`**; não usar GitHub Pages, que continua em `main`.

1. Abrir preview local da branch `codex/analises-calendario-v1`; não usar GitHub Pages.
2. Conferir os 12 meses em desktop e viewport estreito; validar ano anterior/próximo.
3. Conferir Conta e alternar Período global para assegurar que não limita o Calendário.
4. Testar ano vazio, positivo, negativo, somente zeros, inválidos e múltiplos trades no mesmo dia.
5. Conferir tooltip/detalhe acessível e fuso America/Sao_Paulo.
6. Revalidar Análises original, Operações e Estratégias sem executar gravações; registrar em `TESTES.md` e aguardar aceite antes de merge/implantação.

## Pendências de arquitetura e segurança

- **Alta prioridade:** exportar e versionar cópia fiel e saneada de `Código.gs` v1.8 e `appsscript.json` no repositório **privado** `dashboard-wdo-interno`. Conferir versão implantada; não converter relatório de usuário em verificação técnica.
- Criar inventário privado de implantação e fontes (sem guardar tokens em texto livre), protegido por acesso restrito.
- Validar acesso e restauração de cópias independentes de Sheets e imagens do Drive; backups atuais não garantem recuperação total.
- Manter checkpoint `.md` e `.json` sincronizados depois de cada entrega relevante. Uma cópia no Drive é **espelho**, nunca fonte mais atual que `main`.

## Regras de continuidade

Não editar o Dashboard sem buscar o conteúdo atual de `index.html` e SHA. Não reabrir Operações/Estratégias, a menos que alteração relacionada as afete. Nunca executar deleções reais nem gravar trades de teste na produção sem autorização. Corrigir dados e código com teste e readback antes de declarar sucesso.

**Começar pelo checkpoint atualizado, não por suposições sobre chats antigos.**
