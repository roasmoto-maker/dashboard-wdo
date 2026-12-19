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
| Análises: filtros, KPI, tabelas Setup e Direção | APROVADO_USUARIO | Código base em `dae630340339b0585ae4d3431c84bdf48485e0b7`; validação manual registrada abaixo. |
| Análises: aparência e interação reais | APROVADO_USUARIO | Validação manual concluída com sucesso: contas (Todas, Conta Real WDO, Simulador B3), períodos (7/30/90 dias, todo o período, personalizado), limpar filtros, quatro KPIs e tabelas por Setup/Direção. | Verificação no navegador real é **a próxima tarefa**. |
| Análises: Visão Geral V1 | TESTADO_CODIGO | Branch `codex/analises-visao-geral-v1`; regressão em fixture executada para denominador válido, P&L, fator de lucro, taxa, best/worst, expectativa, drawdown, agregação diária/mensal e conjunto vazio. Browser/aceite desta nova área pendente. |\n| Código.gs v1.8 fiel ao repositório privado | PENDENTE_BACKEND | Repositório privado existe, cópia efetiva do Apps Script pendente. |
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
\n## Regressão da Visão Geral V1 (branch `codex/analises-visao-geral-v1`)\n\n- **Passou:** cálculo por fixture com resultado positivo, negativo, empate e inválido; denominador baseado em resultados válidos; fatores/médias, melhor/pior trade; drawdown, agrupamento diário/mensal e estado sem trades/datas.\n- **Passou:** inspeção estática de âncoras e dos fluxos existentes de renderização de Operações, Estratégias, Análises e gráfico patrimonial do dashboard.\n- **Pendente:** validação visual no navegador desta nova área. A implantação não foi alterada; o GitHub Pages de `main` não representa a branch.\n