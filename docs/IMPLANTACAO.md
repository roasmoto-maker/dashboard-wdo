# Implantação e validação — Dashboard WDO

## Antes de editar

1. Consulte `README.md`, `PROJECT_HANDOFF.md` e `ARQUITETURA.md`.
2. Confira o último commit da branch `main` e a versão ativa do Apps Script. Não confunda **commit Git** com **implantação Web App**.
3. Faça backup ou exporte as informações críticas afetadas pela mudança.
4. Identifique se a alteração é apenas de interface, se exige backend ou se altera o esquema do Sheets.

## Mudança somente de frontend

1. Busque a versão corrente de `index.html` no repositório público.
2. Faça alteração limitada, com revisão e teste de sintaxe.
3. Registre commit Git; evite publicar dados de operações ou credenciais.
4. Confira o arquivo em `main` e a publicação no GitHub Pages.
5. Abra https://roasmoto-maker.github.io/dashboard-wdo/ , atualize a página e valide interface, filtros e ações afetadas.
6. Atualize `CHANGELOG.md` e, se necessário, `PROJECT_HANDOFF.md`.

## Mudança envolvendo Apps Script

1. Abra o `Código.gs` real no editor Apps Script da conta proprietária.
2. Compare com a última cópia do **repositório privado**; faça backup antes de sobrescrever.
3. Atualize Código.gs e, se necessário, `appsscript.json`; revise permissões antes de concedê-las.
4. **Implantar → Gerenciar implantações → Editar implantação existente → Nova versão → Implantar**, preservando a URL quando aplicável.
5. Verifique os Logs de execução e faça testes de integração com registros fictícios.
6. Registre no inventário privado a data, versão, implantação e hash/commit do backend.
7. Atualize README/handoff/changelog públicos apenas com informações não sensíveis.

## Mudança no esquema da planilha

- Confirmar abas e cabeçalhos reais do Google Sheets antes de alterar o backend.
- Documentar compatibilidade com as 21 colunas de `Trades` e quatro colunas de `Estratégias`.
- Criar cópia da planilha, validar uma migração sem tocar dados reais e definir retorno à versão anterior.
- Somente depois implantar com aprovação explícita.

## Checklist de regressão

- Operações: leitura, edição, edição em massa, importação CSV, filtros e salvamento.
- Estratégias: sincronização, revisão do catálogo, filtro de conta/período, indicadores, imagens, cloud backup, status, operações vinculadas.
- Análises: mesma base filtrada, resultados, agrupamentos e ausência de edição de trades.
- Sessão: `Manter conectado` somente por opção expressa; `Desconectar` deve remover a credencial persistida.
- Não inserir valores de `WDO_STRATEGY_TOKEN` em documentação ou commit.

## Quando algo falhar

Interrompa novas gravações; preserve logs e backups; compare hash Git e versão Apps Script; **não repita operações que podem duplicar registros** sem confirmar o resultado remoto. Em restauração, use cópia separada antes de tocar produção.
