# Checkpoint de continuidade — Dashboard WDO

**Checkpoint:** WDO-2026-12-19-ANALISES-BASE  
**Data de referência:** 2026-12-19 (America/Sao_Paulo)  
**Estado:** atualizado; validação manual da base de Análises aprovada e Visão Geral V1 implementada em branch de trabalho, aguardando regressão visual/aceite  
**Último commit de frontend funcional auditado nesta fotografia:** [`dae630340339b0585ae4d3431c84bdf48485e0b7`](https://github.com/roasmoto-maker/dashboard-wdo/commit/dae630340339b0585ae4d3431c84bdf48485e0b7)  
**Diretório de continuidade:** [CONTINUIDADE.md](CONTINUIDADE.md)

> O commit indicado registra o código no momento deste checkpoint. Commits posteriores **apenas de documentação** não representam nova versão funcional do Dashboard. Em novo chat, ler o HEAD de `main` e distinguir código, documentação e publicação no GitHub Pages.

## Resumo executivo

- **Operações:** concluída anteriormente e aprovada pelo usuário; preservar importação CSV, edição, edição em massa, proteção de registros e integração com Sheets.
- **Estratégias:** **concluída / auditoria aprovada pelo usuário em 2026-12-19**. Interface compacta escolhida (Opção 1) aprovada; filtros de Conta/Período/Status/Busca/Ordenação, calendário, Cards/Tabela, indicadores, ações, operações vinculadas, imagens anotadas e salvamento/recuperação no Drive funcionaram nos testes reportados.
- **Análises:** filtros, quatro KPIs e tabelas por Setup/Direção foram **validados manualmente pelo usuário**. Foram aprovadas Todas as Contas, Conta Real WDO, Simulador B3, períodos 7/30/90 dias, todo o período e personalizado, botão Limpar filtros e atualização dos indicadores. A Visão Geral V1 está implementada na branch `codex/analises-visao-geral-v1`; regressão de cálculos passou em fixture e aguarda validação visual do usuário. Não foi mesclada nem implantada.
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
**Aprovado pelo usuário no navegador:** filtros Conta/Período (incluindo personalizado), Limpar filtros, quatro KPIs e tabelas por Setup/Direção.  
**Validado por simulações de código:** base inicial de Análises, incluindo fixture de 5 operações. A Visão Geral V1 está implementada na branch `codex/analises-visao-geral-v1`; testes de fixture e inspeção estática passaram, validação visual/aceite pendentes. Não foi mesclada nem implantada.  
**Ainda não verificado:** publicação visível da nova Análises em todos os navegadores; integração do `Código.gs` real com um repositório privado; procedimento completo de restauração de backup; atualização automática garantida dos checkpoints.

## Próxima atividade EXATA

**Aguardar validação do usuário da Visão Geral V1** na branch `codex/analises-visao-geral-v1`. Regressão aritmética em fixtures e inspeção estática passaram; teste visual no navegador permanece pendente. Não mesclar ou implantar antes do aceite.

## Pendências de arquitetura e segurança

- **Alta prioridade:** exportar e versionar cópia fiel e saneada de `Código.gs` v1.8 e `appsscript.json` no repositório **privado** `dashboard-wdo-interno`. Conferir versão implantada; não converter relatório de usuário em verificação técnica.
- Criar inventário privado de implantação e fontes (sem guardar tokens em texto livre), protegido por acesso restrito.
- Validar acesso e restauração de cópias independentes de Sheets e imagens do Drive; backups atuais não garantem recuperação total.
- Manter checkpoint `.md` e `.json` sincronizados depois de cada entrega relevante. Uma cópia no Drive é **espelho**, nunca fonte mais atual que `main`.

## Regras de continuidade

Não editar o Dashboard sem buscar o conteúdo atual de `index.html` e SHA. Não reabrir Operações/Estratégias, a menos que alteração relacionada as afete. Nunca executar deleções reais nem gravar trades de teste na produção sem autorização. Corrigir dados e código com teste e readback antes de declarar sucesso.

**Começar pelo checkpoint atualizado, não por suposições sobre chats antigos.**
