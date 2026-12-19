# Checkpoint de continuidade — Dashboard WDO

**Checkpoint:** WDO-2026-12-19-ANALISES-VISAO-GERAL-V1  
**Data de referência:** 2026-12-19 (America/Sao_Paulo)  
**Estado:** Visão Geral V1 implementada e regressão técnica/visual no navegador local concluída; validação visual final do usuário pendente  
**Último commit de código funcional:** `fecd4a10863ced27b0931e534db4ac1cd89f0cc9`  
**Branch de trabalho:** `codex/analises-visao-geral-v1` (PR #9 em rascunho; sem merge ou implantação)  
**Diretório de continuidade:** [CONTINUIDADE.md](CONTINUIDADE.md)

> O commit indicado é o último commit de código no momento deste checkpoint. Atualizações de documentação podem gerar commits posteriores sem alteração funcional do Dashboard. A branch continua separada de `main`; nenhuma publicação foi feita.

## Resumo executivo

- **Operações:** concluída anteriormente e aprovada pelo usuário; preservar importação CSV, edição, edição em massa, proteção de registros e integração com Sheets.
- **Estratégias:** **concluída / auditoria aprovada pelo usuário em 2026-12-19**. Interface compacta escolhida (Opção 1) aprovada; filtros de Conta/Período/Status/Busca/Ordenação, calendário, Cards/Tabela, indicadores, ações, operações vinculadas, imagens anotadas e salvamento/recuperação no Drive funcionaram nos testes reportados.
- **Análises original:** filtros, quatro KPIs e tabelas por Setup/Direção foram validados manualmente pelo usuário. A regressão local atual confirmou a renderização do resumo e tabelas sem alterar as regras já aprovadas.
- **Visão Geral V1:** implementada na branch `codex/analises-visao-geral-v1`; fixtures e regressão no navegador local passaram. Com Todas as Contas + Todo o período: 19 operações = 8 vencedoras + 9 perdedoras + 2 zeradas; 0 inválidas; taxa = 8 / 19 × 100 = 42,1%. Validação visual final/aceite do usuário pendentes.
- **Outras páginas:** presentes no `index.html`, mas sem encerramento formal nesta fase. Não extrapolar a aprovação de Estratégias.

## Arquitetura realmente utilizada

- Frontend: um `index.html` publicado em GitHub Pages, projeto `roasmoto-maker/dashboard-wdo`, branch `main`; tema escuro, responsivo.
- Backend: Google Apps Script Web App. Usuário informou ter implantado `Código.gs` v1.8, e executou com êxito `setupStrategyImageDrive`. **Não há comparação verificada entre o arquivo implantado e o repositório privado.**
- Dados: Google Sheets privado `Diario_WDO_Scalper`, abas `Trades` (21 colunas) e `Estratégias` (ID, Nome, Status, Dados JSON). Não registrar linhas pessoais nem IDs de planilha no GitHub público.
- Imagens: Google Drive privado, metadados `imageRefs` no catálogo, cache local no navegador; upload pelo botão Salvar no Drive, recuperação pelo botão Carregar do Drive. Remover cópia local não deve apagar ou recuperar automaticamente versão remota contra a escolha do usuário.
- Sessão: token de Estratégias; opção `Manter conectado neste dispositivo` opt-in, com remoção ao desconectar. Script Properties: `WDO_STRATEGY_TOKEN` e `WDO_STRATEGY_IMAGE_FOLDER_ID` — **nomes somente**.
- Importar setups do diário: **desativado por decisão expressa do usuário**.

## Evidências e cuidado com status

**Aprovado pelo usuário:** Operações; Estratégias, incluindo visual compacto e testes finais dos filtros/indicadores; recuperação da imagem no Drive em janela anônima; persistência de ações no catálogo.  
**Aprovado pelo usuário no navegador:** filtros Conta/Período (incluindo personalizado), Limpar filtros, quatro KPIs e tabelas por Setup/Direção da Análises original.  
**Visão Geral V1 testada nesta branch:** fixture para positivos, negativos, zero, inválidos/vazios e série sem trades; preview local conferiu 19 operações, 8/9/2/0, taxa 42,1%, painel de datas oculto em Todo o período e navegação/renderização de Análises, Operações e Estratégias. A validação visual final do usuário continua pendente.  
**Não verificado:** publicação visível da nova Análises em navegadores; integração do `Código.gs` real com um repositório privado; procedimento completo de restauração de backup; atualização automática garantida dos checkpoints.

## Próxima atividade EXATA

**Aguardar validação visual final do usuário** da Visão Geral V1 na branch `codex/analises-visao-geral-v1`. Não mesclar, publicar ou marcar como aprovada pelo usuário antes do aceite.

## Pendências de arquitetura e segurança

- **Alta prioridade:** exportar e versionar cópia fiel e saneada de `Código.gs` v1.8 e `appsscript.json` no repositório **privado** `dashboard-wdo-interno`. Conferir versão implantada; não converter relatório de usuário em verificação técnica.
- Criar inventário privado de implantação e fontes (sem guardar tokens em texto livre), protegido por acesso restrito.
- Validar acesso e restauração de cópias independentes de Sheets e imagens do Drive; backups atuais não garantem recuperação total.
- Manter checkpoint .md e .json sincronizados depois de cada entrega relevante. Uma cópia no Drive é **espelho**, nunca fonte mais atual que `main`.

## Regras de continuidade

Não editar o Dashboard sem buscar o conteúdo atual de `index.html` e SHA. Não reabrir Operações/Estratégias, a menos que alteração relacionada as afete. Nunca executar deleções reais nem gravar trades de teste na produção sem autorização. Corrigir dados e código com teste e readback antes de declarar sucesso.

**Começar pelo checkpoint atualizado, não por suposições sobre chats antigos.**