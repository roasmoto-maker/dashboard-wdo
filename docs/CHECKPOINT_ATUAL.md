# Checkpoint de continuidade — Dashboard WDO

**Checkpoint:** WDO-2026-12-19-ANALISES-COMPARAR-V2  
**Data de referência:** 2026-12-19 (America/Sao_Paulo)  
**Estado:** Calendário V1 e Comparar V2 validados localmente pelo usuário; quatro correções da auditoria técnica retestadas e aprovadas. PR #10 de Comparar V2 aberto para revisão; sem merge ou publicação.  
**Base de `main` conferida:** `3c3553d059760f87667903d4ab6664a530d43a3d`  
**Baseline funcional previamente auditado em `main`:** [`dae630340339b0585ae4d3431c84bdf48485e0b7`](https://github.com/roasmoto-maker/dashboard-wdo/commit/dae630340339b0585ae4d3431c84bdf48485e0b7)  
**Base funcional do Calendário V1:** `e208703de505a1ea7b9ed8463bfb90c89436ba6f`  
**Commit funcional original de Comparar V2:** `e4ebfd11636c5b5e6b67ec57d2f61cfcec448710`  
**Commit de correções da auditoria:** `0428d750902d4e0d2cca3430cdd63d213863549f`  
**Diretório de continuidade:** [CONTINUIDADE.md](CONTINUIDADE.md)

> O commit indicado registra o código no momento deste checkpoint. Commits posteriores **apenas de documentação** não representam nova versão funcional do Dashboard. Em novo chat, ler o HEAD de `main` e distinguir código, documentação e publicação no GitHub Pages.

## Resumo executivo

- **Operações:** concluída anteriormente e aprovada pelo usuário; preservar importação CSV, edição, edição em massa, proteção de registros e integração com Sheets.
- **Estratégias:** **concluída / auditoria aprovada pelo usuário em 2026-12-19**. Interface compacta escolhida (Opção 1) aprovada; filtros de Conta/Período/Status/Busca/Ordenação, calendário, Cards/Tabela, indicadores, ações, operações vinculadas, imagens anotadas e salvamento/recuperação no Drive funcionaram nos testes reportados.
- **Análises:** filtros globais, quatro KPIs e tabelas Setup/Direção aprovados. **Calendário V1:** usuário aprovou 12 meses, navegação anual e popup de detalhe diário. **Comparar V2:** usuário aprovou seletores, períodos, independência dos grupos, até cinco grupos, cinco resoluções responsivas, regressão das páginas e quatro retestes corretivos da auditoria. A revisão exaustiva de cada linha da tabela e variante dos gráficos continua pendente antes do merge. A Visão Geral V1 permanece separada na `codex/analises-visao-geral-v1` / PR #9.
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
**Aprovado pelo usuário:** Análises existente, filtros e tabelas de Setup/Direção; Calendário V1 com visão anual e popup diário; Comparar V2 com filtros, grupos, responsividade, regressão e retestes corretivos. A cobertura exaustiva linha a linha da tabela e de todas as variantes gráficas não foi registrada como concluída.  
**Ainda não verificado:** publicação visível da nova Análises em todos os navegadores; integração do `Código.gs` real com um repositório privado; procedimento completo de restauração de backup; atualização automática garantida dos checkpoints.

## Próxima atividade EXATA

**Revisar o [PR #10 — Análises: Calendário V1 e Comparar V2](https://github.com/roasmoto-maker/dashboard-wdo/pull/10). Conferir diff, checks automáticos, escopo dos arquivos e comentários. A revisão detalhada da tabela/gráficos permanece uma pendência antes do merge. Não fazer merge, publicar ou implantar sem autorização explícita separada.

## Pendências de arquitetura e segurança

- **Alta prioridade:** exportar e versionar cópia fiel e saneada de `Código.gs` v1.8 e `appsscript.json` no repositório **privado** `dashboard-wdo-interno`. Conferir versão implantada; não converter relatório de usuário em verificação técnica.
- Criar inventário privado de implantação e fontes (sem guardar tokens em texto livre), protegido por acesso restrito.
- Validar acesso e restauração de cópias independentes de Sheets e imagens do Drive; backups atuais não garantem recuperação total.
- Manter checkpoint `.md` e `.json` sincronizados depois de cada entrega relevante. Uma cópia no Drive é **espelho**, nunca fonte mais atual que `main`.

## Regras de continuidade

Não editar o Dashboard sem buscar o conteúdo atual de `index.html` e SHA. Não reabrir Operações/Estratégias, a menos que alteração relacionada as afete. Nunca executar deleções reais nem gravar trades de teste na produção sem autorização. Corrigir dados e código com teste e readback antes de declarar sucesso.

**Começar pelo checkpoint atualizado, não por suposições sobre chats antigos.**


## Comparar V2 — estado técnico

- Módulo independente em Análises, até cinco grupos com cor por grupo, filtros primários multisseleção, Conta herdada/própria, Período herdado/próprio e filtros avançados dos campos presentes na aba Trades.
- Reutiliza `diaryFilterNumber()`, `diaryClassification()`, `tradeDateParts()`, `diaryFilterSeconds()` e `normalizeTradeDuration()`. A comparação tem agregado próprio para preservar a semântica de contagem e de resultados inválidos sem alterar Estratégias.
- Fórmulas: operações = todos os registros filtrados; resultado válido = parse numérico incluindo zero; acerto = vencedoras/resultados válidos; lucro/prejuízo bruto = somas positivas e módulo das negativas; fator de lucro = lucro bruto/prejuízo bruto; expectativa = resultado líquido/resultados válidos; drawdown = pico a vale do acumulado dos resultados, não patrimônio.
- Tabela por categorias; gráficos temporais e comparativos; distribuição por característica; snapshot recalculado somente por “Comparar grupos”. Alterar grupos/filtros avisa que a execução anterior está desatualizada.
- Limitações: sem Tags na fonte, custos, capital inicial, retorno sobre capital ou integração/gravação; sequência e intervalo requerem timestamps reconhecidos. Filtros avançados e todos os estados ainda aguardam matriz completa de validação do usuário. Os prints Path Trader mencionados na especificação não vieram junto ao arquivo de texto; o visual seguiu Estratégias do Dashboard.


## Auditoria técnica — resultado

Os cinco achados foram tratados no código/documentação. O usuário confirmou no preview local os quatro cenários corretivos: cronologia ausente/mista; Fator de Lucro no gráfico de barras; estabilidade das cores ao remover grupo; saldo sem resultados válidos. As correções de código estão no commit `0428d750902d4e0d2cca3430cdd63d213863549f`. A documentação de aceite foi atualizada em 2026-12-19.

**Pendente antes do merge:** revisão detalhada de todas as linhas da tabela comparativa e das variantes dos gráficos. As validações de responsividade e regressão foram aprovadas pelo usuário em cinco resoluções e nas páginas Operações, Estratégias, Análises/Desempenho, Calendário, Comparar, Contas e navegação.
