# Registro de testes — Dashboard WDO

**Atualizado em 2026-12-19.** As categorias não são intercambiáveis:
- `APROVADO_USUARIO`: teste funcional confirmado na interface pelo proprietário.
- `TESTADO_CODIGO`: análise estática, sintaxe ou cenário simulado; não prova implantação real.
- `PENDENTE_UI`: existe código, falta teste no navegador.
- `PENDENTE_BACKEND`: cópia/implantação do servidor ainda não comparada.

| Componente | Estado | Evidência e limite |
| --- | --- | --- |
| Operações (edição, edição em massa, CSV e integração) | APROVADO_USUARIO | Validação em conversa anterior; manter regressão quando mudar integração. |
| Estratégias: cadastro, regras, vídeo, Cards/Tabela e filtros | APROVADO_USUARIO | Sete etapas auditadas; testes finais de filtros e indicadores aprovados em 19/12. |
| Estratégias: imagem e anotações locais | APROVADO_USUARIO | Salvamento e readback confirmados pelo usuário. |
| Estratégias: Google Drive | APROVADO_USUARIO | Imagem recuperada em janela anônima, fora do navegador original. |
| Estratégias: conexões e status em massa | APROVADO_USUARIO | Operações de teste do usuário; no futuro, usar somente registros fictícios. |
| Estratégias: visualizador vinculado de trade | APROVADO_USUARIO | Abrir/voltar sem perder contexto; modo de leitura incorporado ao código. |
| Estratégias: layout compacto Opção 1 | APROVADO_USUARIO | Print e confirmação após commit `5052760`. |
| Análises: filtros, KPI, tabelas Setup e Direção | APROVADO_USUARIO | Validação manual aprovada: contas Todas/Conta Real WDO/Simulador B3; períodos 7/30/90 dias, todo o período e personalizado; Limpar filtros, quatro KPIs e tabelas Setup/Direção. |
| Análises: aparência e interação da base existente | APROVADO_USUARIO | Validação manual anterior registrada pelo usuário; a Visão Geral V1 está em branch separada e não incorporada à `main`. |
| Código.gs v1.8 fiel ao repositório privado | PENDENTE_BACKEND | Repositório privado existe, cópia efetiva do Apps Script pendente. |
| Calendário V1 em Análises | TESTADO_CODIGO / PENDENTE_UI | Branch `codex/analises-calendario-v1`; fixture verificou ano, Conta sem filtro de Período, datas São Paulo, zero/inválido, meses e detalhe do dia. Validação visual final pendente. |
| Recuperação total após perda de dados/conta | PENDENTE_BACKEND | Teste de restauração em ambiente isolado ainda não realizado. |

## Teste orientado atual — Análises

1. [ ] Atualizar a aplicação e abrir Análises.
2. [ ] Conferir Operações, Acerto, Resultado acumulado e Expectância por trade.
3. [ ] Alterar Conta, Período, Datas personalizadas; conferir mudanças sem recarregar o Diário.
4. [ ] Clicar em Limpar filtros; confirmar estado padrão sem alterar dados.
5. [ ] Conferir a soma das linhas por Setup e por Direção e a classificação de ganhos, perdas e empates.
6. [ ] Registrar screenshot, data, filtro aplicado e resultado observado (sem dados pessoais em Git público).
7. [ ] Marcar como APROVADO_USUARIO somente após resposta explícita.

## Cenário de regressão histórica (não é dado atual)

A estratégia Rompimento de Range com Fluxo foi validada historicamente com 5 operações, 4 ganhos, 1 perda e resultado de R$ 420. Esses valores só são úteis como fixture se o mesmo conjunto de trades estiver presente. Não tratar como resultado de produção atual.

## Como registrar um novo teste

- Data / página:
- Commit do código testado:
- Publicação verificada? (GitHub Pages / Apps Script):
- Conta e período (usar descrições genéricas; **sem registros pessoais**):
- Passos e resultado esperado:
- Resultado observado e captura privada:
- Estado: APROVADO_USUARIO, TESTADO_CODIGO, PENDENTE_UI ou FALHA:
- Follow-up/correção/commit:

## Regressão do Calendário V1 (branch `codex/analises-calendario-v1`)

- **Passou:** compilação sintática dos scripts inline.
- **Passou:** fixtures com Conta selecionada, múltiplos trades no mesmo dia, resultado positivo/negativo/zero, inválido/vazio, conta não selecionada e virada UTC → data São Paulo.
- **Passou:** renderização dos 12 meses; ano sem trades; ano somente com empates; ano com dados inválidos; estados de resultado anual positivo/negativo; detalhe ao selecionar um dia.
- **Passou:** inspeção estática confirmou independência do filtro de Período e uso de `diaryFilterNumber()`, `diaryClassification()` e `tradeDateParts()`.
- **APROVADO_USUARIO:** o usuário validou visualmente os 12 meses, navegação anual e popup de resumo ao selecionar um dia no preview local. A Visão Geral V1 continua separada no PR #9.
- **Não executado:** testes de edição/gravação ou integração contra produção.


## Comparar V2 — validação incremental (branch `codex/analises-comparar-v1`)

- **Passou — sintaxe:** compilação do script inline e verificação de IDs únicos do módulo Comparar.
- **Passou — fixture matemática isolada:** 4 operações (1 positiva, 1 negativa, 1 empate e 1 inválida); contagem total/válida/inválida, lucro/prejuízo bruto, saldo, fator de lucro, taxa, média/expectativa, payoff, drawdown, dias com operações e exclusão de dia inválido dos cálculos de P&L conferidos.
- **Passou — preview local no navegador:** abas Desempenho, Calendário e Comparar abriram; comparação renderizou resumo por grupo e tabela; Comparação gráfica iniciou recolhida e alternou entre linha e barras; controles de filtros avançados mostraram tipos reais e opções de texto/preenchimento para Observações.
- **Passou — grupos/snapshot:** criar do 2º ao 5º grupo; bloqueio funcional do 6º; remoção do grupo adicional; alteração estrutural exibiu aviso de snapshot desatualizado sem substituir os resultados anteriores.
- **Regressão visual básica:** Operações manteve a tabela e ações visíveis; Estratégias manteve filtros, resumo e cards; Calendário manteve navegação anual e os 12 meses; Desempenho manteve quatro KPIs e tabelas Setup/Direção.
- **APROVADO_USUARIO — interface e fluxos validados:** menus compactos de Ativo/Setup/Direção; períodos e datas personalizadas; independência dos grupos; filtros principais; até cinco grupos; responsividade em 1440×900, 1024×768, 768×1024, 390×844 e 360×800; regressão de Operações, Estratégias, Análises/Desempenho, Calendário, Comparar, Contas e navegação geral.
- **APROVADO_USUARIO — reteste das correções da auditoria:** cronologia ausente/mista não apresenta drawdown/sequências parciais; Fator de Lucro no gráfico de barras usa razão/formatação correta; cores permanecem associadas aos grupos após remoção intermediária; grupos sem resultados numéricos válidos não exibem saldo zero artificial. Confirmação explícita do usuário após o commit `0428d750902d4e0d2cca3430cdd63d213863549f`.
- **PENDENTE_UI — cobertura aprofundada:** conferência exaustiva, linha a linha, de todas as métricas da tabela e de todas as variantes/séries dos gráficos, incluindo comparações contra cada grupo de referência. Essa auditoria detalhada foi adiada pelo usuário e deve ser concluída durante a revisão do PR ou antes do merge.
- **Não executado:** editar/gravar operações, gravar na planilha, integração backend, produção, merge ou publicação. O preview só leu dados que o Dashboard já carrega.


## Auditoria técnica Comparar V2 — correções aplicadas

- **Corrigido no código:** drawdown e sequências agora ficam indisponíveis (`—`) quando qualquer operação do grupo não possui timestamp reconhecido; evita apresentar uma série parcial como completa.
- **Corrigido no código:** gráfico de barras seleciona `profitFactor` e formata o valor como razão, não quantidade/moeda.
- **Corrigido no código:** renderização preserva a cor armazenada no objeto do grupo, inclusive após remoção de grupo intermediário.
- **Corrigido no código:** saldo líquido é `null` quando não há resultados numéricos válidos; zero continua sendo válido quando existe operação empatada ou soma válida igual a zero.
- **APROVADO_USUARIO:** reteste no preview local dos quatro achados acima confirmado pelo usuário. Correções no commit `0428d750902d4e0d2cca3430cdd63d213863549f`.
- **Commit de correção:** `0428d750902d4e0d2cca3430cdd63d213863549f`. Não houve PR, merge, alteração de `main` ou publicação.


## Fechamento de validação do Comparar V2 — 2026-12-19

- O usuário confirmou a aprovação dos quatro cenários de correção da auditoria técnica e das cinco resoluções responsivas.
- Regressão manual confirmada pelo usuário: Operações, Estratégias, Análises/Desempenho, Calendário, Comparar, Contas e navegação geral.
- Menus de seleção, períodos, independência dos grupos e configuração de até cinco grupos foram previamente validados pelo usuário.
- **Limite do aceite:** não registrar como exaustiva a revisão de cada linha da tabela e de cada combinação/variante de gráfico. Essa etapa foi pulada a pedido do usuário e permanece pendente para a revisão final antes do merge.
- Não houve escrita na planilha, teste de backend, merge ou publicação em produção nesta validação.

- **PR #10:** aberto para revisão de `codex/analises-comparar-v1` em `main`; não mesclado. A revisão detalhada da tabela e gráficos permanece pendente antes do merge.

- **CI documental do PR #10:** workflow `Verificar continuidade documental` concluído com sucesso após alinhar `verified_code_commit` entre checkpoint JSON e Markdown. Run: [50514844587](https://github.com/roasmoto-maker/dashboard-wdo/actions/runs/50514844587).
