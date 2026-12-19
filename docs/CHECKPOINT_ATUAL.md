# Checkpoint de continuidade — Dashboard WDO

**Checkpoint:** WDO-2026-12-19-ANALISES-COMPARAR-V2  
**Data de referência:** 2026-12-19 (America/Sao_Paulo)  
**Estado:** Calendário V1 funcionalmente encerrado e aprovado pelo usuário após bateria visual completa no preview (12 meses, popup diário, filtros, limpeza, navegação anual, ano vazio, bissexto e separação por Conta). Comparar V2: auditoria estática detalhada concluída; reteste visual pós-correções adicionais permanece pendente. PR #10 aberto; sem merge ou publicação.  
**Base de `main` conferida:** `3c3553d059760f87667903d4ab6664a530d43a3d`  
**Baseline funcional previamente auditado em `main`:** [`dae630340339b0585ae4d3431c84bdf48485e0b7`](https://github.com/roasmoto-maker/dashboard-wdo/commit/dae630340339b0585ae4d3431c84bdf48485e0b7)  
**Base funcional do Calendário V1:** `e208703de505a1ea7b9ed8463bfb90c89436ba6f`  
**Commit funcional original de Comparar V2:** `e4ebfd11636c5b5e6b67ec57d2f61cfcec448710`  
**Commit de correções anteriores da auditoria:** `0428d750902d4e0d2cca3430cdd63d213863549f`  
**Último commit funcional do Comparar V2:** `3ead8f4aff7efdf72d64fe17d9298f3e862bd5e6`  
**Diretório de continuidade:** [CONTINUIDADE.md](CONTINUIDADE.md)

> O commit indicado registra o código no momento deste checkpoint. Commits posteriores **apenas de documentação** não representam nova versão funcional do Dashboard. Em novo chat, ler o HEAD de `main` e distinguir código, documentação e publicação no GitHub Pages.

## Resumo executivo

- **Operações:** concluída anteriormente e aprovada pelo usuário; preservar importação CSV, edição, edição em massa, proteção de registros e integração com Sheets.
- **Estratégias:** **concluída / auditoria aprovada pelo usuário em 2026-12-19**. Interface compacta escolhida (Opção 1) aprovada; filtros de Conta/Período/Status/Busca/Ordenação, calendário, Cards/Tabela, indicadores, ações, operações vinculadas, imagens anotadas e salvamento/recuperação no Drive funcionaram nos testes reportados.
- **Análises:** filtros globais, quatro KPIs e tabelas Setup/Direção aprovados. **Calendário V1:** encerrado funcionalmente e aprovado após validação de popup diário, 12 meses, períodos, Conta, Limpar filtros, navegação anual, ano sem operações e ano bissexto. **Comparar V2:** fluxos, grupos, responsividade, regressão e quatro retestes anteriores foram aprovados pelo usuário. A revisão estática posterior cobriu 45 métricas, 12 opções de gráficos e 10 campos de distribuição; correções adicionais estão nos commits c28e5c1, f2bf7e9, b922411 e 3ead8f4. O reteste visual dessas correções ainda está pendente. A Visão Geral V1 permanece separada na `codex/analises-visao-geral-v1` / PR #9.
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
**Aprovado pelo usuário:** Análises existente, filtros e tabelas de Setup/Direção; Calendário V1 completo (visão anual, popup, limpeza, navegação, ano vazio, bissexto e Conta); fluxos anteriores do Comparar V2, grupos, responsividade, regressão e quatro retestes corretivos. **TESTADO_CODIGO após os commits c28e5c1, f2bf7e9, b922411 e 3ead8f4:** auditoria estática detalhada e fixtures matemáticas/gráficas. **Pendente:** reteste visual das correções novas do Comparar V2 no preview.  
**Ainda não verificado:** publicação visível da nova Análises em todos os navegadores; integração do `Código.gs` real com um repositório privado; procedimento completo de restauração de backup; atualização automática garantida dos checkpoints.

## Próxima atividade EXATA

**Próxima atividade:** Calendário V1 encerrado funcionalmente. Retestar no preview as correções adicionais do Comparar V2 descritas em TESTES.md; depois conferir novamente os seis arquivos, checks, comentários e conflitos do PR #10. Não fazer merge, publicar ou implantar sem autorização explícita separada.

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
- Limitações: sem Tags na fonte, custos, capital inicial, retorno sobre capital ou integração/gravação; drawdown e sequências exigem resultados válidos e horários reconhecidos/únicos; intervalo médio exige horários únicos. Filtros avançados e os estados corrigidos aguardam reteste visual no preview. Os prints Path Trader mencionados na especificação não vieram junto ao arquivo de texto; o visual seguiu Estratégias do Dashboard.


## Auditoria detalhada de métricas e gráficos — 2026-12-19

- **Cobertura de código:** 45 métricas únicas na tabela; 12 opções de gráfico; 10 campos de distribuição. Todas as chaves da tabela resolvem para valores definidos.
- **Cálculos:** resultado zero permanece empate válido; resultado vazio/inválido é excluído do P&L; nota 0 é Sem avaliação; sem amostra numérica, exibir —, não zero artificial.
- **Risco:** drawdown e sequências só são apresentados quando todas as operações têm resultado válido, data/hora reconhecida e timestamp único. O gráfico de drawdown acompanha o pico a vale por operação e seu último ponto coincide com a tabela.
- **Comparação:** cada grupo é comparado individualmente com o grupo de referência; diferenças de assertividade usam pontos percentuais e cada grupo possui coluna própria de diferença em relação à referência. Resultado médio e expectativa matemática, matematicamente idênticos neste modelo, aparecem uma única vez.
- **Gráficos:** barras negativas partem do eixo zero; tipo Linha é desabilitado para métricas agregadas; séries sinalizam trades sem data e dias parciais; eixo de datas inclui ano quando há mais de um ano.
- **Estado:** commits c28e5c10aa5d36945cc6714e5eb65d2e75284bf1, f2bf7e92c18e89f719fad49dda08f1d39cb99651, b922411e40f3c87be40db67d79fac5703ddeb58b e 3ead8f4aff7efdf72d64fe17d9298f3e862bd5e6. Scripts inline compilam; IDs estáticos únicos; fixtures matemáticas e simulações de gráficos passaram.
- **Pendente:** reteste visual das correções novas no preview e confirmação explícita do usuário. Sem merge, produção ou escrita no Sheets.

