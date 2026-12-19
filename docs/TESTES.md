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
- **Pendente:** teste visual em navegador da nova branch e aprovação do usuário. A nova branch parte da `main`; a Visão Geral V1 continua separada no PR #9 e não foi copiada.
- **Não executado:** testes de edição/gravação ou integração contra produção.


## Comparar V2 — validação incremental (branch `codex/analises-comparar-v1`)

- **Passou — sintaxe:** compilação do script inline e verificação de IDs únicos do módulo Comparar.
- **Passou — fixture matemática isolada:** 4 operações (1 positiva, 1 negativa, 1 empate e 1 inválida); contagem total/válida/inválida, lucro/prejuízo bruto, saldo, fator de lucro, taxa, média/expectativa, payoff, drawdown, dias com operações e exclusão de dia inválido dos cálculos de P&L conferidos.
- **Passou — preview local no navegador:** abas Desempenho, Calendário e Comparar abriram; comparação renderizou resumo por grupo e tabela; Comparação gráfica iniciou recolhida e alternou entre linha e barras; controles de filtros avançados mostraram tipos reais e opções de texto/preenchimento para Observações.
- **Passou — grupos/snapshot:** criar do 2º ao 5º grupo; bloqueio funcional do 6º; remoção do grupo adicional; alteração estrutural exibiu aviso de snapshot desatualizado sem substituir os resultados anteriores.
- **Regressão visual básica:** Operações manteve a tabela e ações visíveis; Estratégias manteve filtros, resumo e cards; Calendário manteve navegação anual e os 12 meses; Desempenho manteve quatro KPIs e tabelas Setup/Direção.
- **Pendente_UI:** validação visual e funcional completa pelo usuário em desktop e mobile; combinações de cada filtro, datas independentes, 5 séries, distribuição categórica, valores vazios/inválidos em todos os campos, mudanças globais com herança mista e diferenças contra referências diferentes.
- **Não executado:** editar/gravar operações, gravar na planilha, integração backend, produção, merge ou publicação. O preview só leu dados que o Dashboard já carrega.


## Auditoria técnica Comparar V2 — correções aplicadas

- **Corrigido no código:** drawdown e sequências agora ficam indisponíveis (`—`) quando qualquer operação do grupo não possui timestamp reconhecido; evita apresentar uma série parcial como completa.
- **Corrigido no código:** gráfico de barras seleciona `profitFactor` e formata o valor como razão, não quantidade/moeda.
- **Corrigido no código:** renderização preserva a cor armazenada no objeto do grupo, inclusive após remoção de grupo intermediário.
- **Corrigido no código:** saldo líquido é `null` quando não há resultados numéricos válidos; zero continua sendo válido quando existe operação empatada ou soma válida igual a zero.
- **Pendente de teste:** reexecutar sintaxe, fixtures para datas ausentes/mistas, fator de lucro, remoção de grupo e grupos sem resultado válido; validar no preview local antes de aprovar PR.
- **Commit de correção:** `0428d750902d4e0d2cca3430cdd63d213863549f`. Não houve PR, merge, alteração de `main` ou publicação.
