# Handoff do Dashboard WDO para outra IA ou desenvolvedor

**Estado de referência:** 19/12/2026. **Leia o HEAD de `main` antes de trabalhar; esta nota não substitui o código.**

> **Continuidade:** a fotografia mais recente deve ser consultada em [CHECKPOINT_ATUAL.md](CHECKPOINT_ATUAL.md), com estado equivalente em [CHECKPOINT_ATUAL.json](CHECKPOINT_ATUAL.json). Leia [CONTINUIDADE.md](CONTINUIDADE.md) antes deste handoff. Este documento descreve o contexto amplo e pode ficar defasado entre checkpoints.

## Orientação inicial

- Site: https://roasmoto-maker.github.io/dashboard-wdo/
- Frontend público: https://github.com/roasmoto-maker/dashboard-wdo, branch `main`, arquivo `index.html`.
- Backend real: Google Apps Script (arquivo `Código.gs`; versão funcional relatada: v1.8). O repositório privado de continuidade foi criado e possui documentação inicial, mas a cópia fiel do backend e manifesto **ainda precisa ser importada e conferida**.
- Base operacional: Google Sheets, com abas `Trades` e `Estratégias`.
- Arquivos de imagem: Google Drive privado, referenciados por metadados de Estratégias, com cache local no navegador.
- **Credenciais não devem ser expostas**. O frontend usa `WDO_STRATEGY_TOKEN` para autenticar operações de catálogo e `WDO_STRATEGY_IMAGE_FOLDER_ID` para identificar a pasta de imagens no Script Properties; documente apenas os nomes, não os valores.

## Páginas e estágio

- **Operações:** testada anteriormente pelo usuário, com edição, edição em massa, CSV e integração ao Sheets. Não reabrir escopo salvo se alterações futuras a afetarem.
- **Estratégias:** **concluída e aprovada pelo usuário** após auditoria em 19/12/2026; possui lista Cards/Tabela, busca, status, ordenação, filtro conta/período/calendário, indicadores, detalhes, regras, vídeos, imagens, anotações locais, salvamento/recuperação no Drive, conexão persistente opcional, ações em massa, duplicação, status, exclusão protegida e operações vinculadas com modo de leitura/edição.
- **Análises:** **em desenvolvimento**; primeira revisão implementou filtros de Conta/Período e calendário, KPIs coerentes e tabelas por Setup e Direção. Ainda **aguarda validação visual/funcional do usuário**.
- **Demais páginas:** existentes no frontend; não assumir aprovação funcional pela simples presença.

## Esquema dos dados de Trades

Colunas da aba `Trades` (21): `ID`, `DATA /Hora`, `Ativo`, `Conta`, `Direcao`, `Contratos`, `Pontos`, `Setup`, `Duracao`, `Resultado`, `Ganho Max.`, `Perda Max.`, `Observações`, `Emoção`, `GE`, `Mov Pre`, `Stop`, `Fluxo`, `Link Youtube`, `Avaliação do Trade`, `Classificação`. Preservar ordem e compatibilidade com o backend real, confirmando sempre pelo código e pelo cabeçalho da planilha.

Aba `Estratégias`: `ID`, `Nome`, `Status`, `Dados JSON`. O catálogo salva metadados; imagens podem ficar locais e seus IDs remotos em `imageRefs`.

## Rotinas frontend relevantes (conferir no HEAD)

- `getFilteredTrades()`: filtra operações pela Conta e Período gerais do Dashboard.
- `diaryFilterNumber()` e `diaryClassification()`: normalização e classificação de resultados.
- `strategyMetrics(rows)`: fonte de indicadores de Estratégias e da primeira versão revisada de Análises.
- `renderStrategiesGrid()` e `renderStrategyDetail()`: lista e detalhe.
- `syncStrategyCatalog()` e `persistStrategyDraft()`: leitura/gravação do catálogo com revisão e token.
- `backupStrategyImagesToDrive()` e `restoreStrategyImagesFromDrive()`: imagens privadas; preservar cópias locais e tratar falhas.
- `renderAnalysisPage()`: análises por Setup e Direção, dependentes de `getFilteredTrades()`.

## Regras importantes

1. **Não sobrescrever Trades nem fazer exclusões reais em testes.** Use dados fictícios identificados.
2. **Não publicar segredos em GitHub/Docs.** Repositório atual é público.
3. A aplicação usa Google Apps Script implantado como Web App. **Commit do frontend não implanta o backend.** Registre os dois separadamente.
4. Não alterar nomes de setup existentes inadvertidamente: os trades históricos vinculam Estratégias pelo campo `Setup`.
5. Imagens locais podem não existir em outro navegador; sincronize metadados e recupere do Drive conforme referências.
6. A preferência `Manter conectado` guarda o token no armazenamento persistente do navegador. É opt-in; deve permitir apagá-lo ao desconectar.
7. A opção de importar setups do diário permanece **inativa**, por decisão do usuário.
8. Novas alterações devem ter validação no navegador e atualização da documentação.

## Referência histórica de cálculo

Em um teste aprovado, a estratégia `Rompimento de Range com Fluxo` tinha 5 trades, 4 ganhos, 1 perda, acerto 80%, resultado R$ 420,00, profit factor ~5,67 e drawdown R$ 90,00. Isso é uma **referência histórica de testes**, não uma promessa de que os dados atuais continuarão iguais.

## Próxima ação autorizada

Continuar a evolução de **Análises** após validar com o usuário a primeira implementação, preservando as abas concluídas. Antes de qualquer mudança, releia o código-fonte e verifique as versões de produção.

## Fonte de recuperação

Leia [ARQUITETURA.md](ARQUITETURA.md), [IMPLANTACAO.md](IMPLANTACAO.md), [RECUPERACAO.md](RECUPERACAO.md) e [CHANGELOG.md](CHANGELOG.md). Solicite ao proprietário acesso ao inventário **privado** e ao backend versionado se precisar alterar integrações.
