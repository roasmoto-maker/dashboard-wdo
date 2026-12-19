# Checkpoint de continuidade — Dashboard WDO

**Checkpoint:** WDO-2026-12-19-ANALISES-COMPARAR-V2  
**Data de referência:** 2026-12-19 (America/Sao_Paulo)  
**Estado:** Comparar V2 implementada na branch `codex/analises-comparar-v1`; auditoria identificou cinco achados e seis alterações de correção foram registradas no commit `0428d750902d4e0d2cca3430cdd63d213863549f`; reteste pós-correção pendente  
**Base de `main` conferida:** `3c3553d059760f87667903d4ab6664a530d43a3d`  
**Base funcional do Calendário V1:** `e208703de505a1ea7b9ed8463bfb90c89436ba6f`  
**Commit funcional original de Comparar V2:** `e4ebfd11636c5b5e6b67ec57d2f61cfcec448710`  
**Commit de correções da auditoria:** `0428d750902d4e0d2cca3430cdd63d213863549f`  
**Diretório de continuidade:** [CONTINUIDADE.md](CONTINUIDADE.md)

> O commit indicado registra o código no momento deste checkpoint. Commits posteriores **apenas de documentação** não representam nova versão funcional do Dashboard. Em novo chat, ler o HEAD de `main` e distinguir código, documentação e publicação no GitHub Pages.

## Resumo executivo

- **Operações:** concluída anteriormente e aprovada pelo usuário; preservar importação CSV, edição, edição em massa, proteção de registros e integração com Sheets.
- **Estratégias:** **concluída / auditoria aprovada pelo usuário em 2026-12-19**. Interface compacta escolhida (Opção 1) aprovada; filtros de Conta/Período/Status/Busca/Ordenação, calendário, Cards/Tabela, indicadores, ações, operações vinculadas, imagens anotadas e salvamento/recuperação no Drive funcionaram nos testes reportados.
- **Análises:** filtros globais, quatro KPIs e tabelas Setup/Direção foram validados manualmente pelo usuário. **Calendário V1** e **Comparar V2** estão presentes nesta branch, com testes locais; validação visual integral pelo usuário pendente. A Visão Geral V1 permanece separada na `codex/analises-visao-geral-v1` / PR #9, não foi usada como base nem incorporada.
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

**Validar visual e funcionalmente Comparar V2 no preview local da branch `codex/analises-comparar-v1`** em `http://127.0.0.1:8767/`; não usar GitHub Pages.

1. Revisar layout desktop/mobile, filtros independentes e herança de Conta/Período por grupo.
2. Percorrer grupos 2–5, adicionar/remover, renomear e confirmar que o sexto não é criado.
3. Validar combinações de filtros avançados, snapshots desatualizados, tabela, grupo de referência, gráficos e distribuição.
4. Confirmar a coerência dos casos zero, resultado inválido/vazio, dias sem trade e ausência de dados.
5. Registrar o aceite ou os ajustes solicitados. Não criar PR, fazer merge ou implantação sem autorização posterior.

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


## Auditoria técnica — correções pendentes de reteste

A auditoria no commit `1ec97ce6c8dc0b7325caa12346294e52dda0ad27` identificou: métricas de drawdown/sequências parciais com datas ausentes; fator de lucro mapeado/formado incorretamente no gráfico de barras; cor dependente da posição; saldo zero ambíguo sem resultado válido; documentação desatualizada. As correções de código foram registradas em `0428d750902d4e0d2cca3430cdd63d213863549f`. Retestes automatizados e no preview ainda precisam ser executados; portanto, não considerar auditoria encerrada nem abrir/aprovar PR ainda.
