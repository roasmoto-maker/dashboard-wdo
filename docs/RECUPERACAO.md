# Plano de recuperação — Dashboard WDO

Procedimento para recuperar ou continuar o projeto mesmo sem o histórico deste ChatGPT.

> Antes de restaurar, leia o [checkpoint atual](CHECKPOINT_ATUAL.md), o [protocolo entre chats](PROTOCOLO_CONTINUIDADE.md) e o [registro de testes](TESTES.md). Não confunda réplica de documentação com backup de dados operacionais.

## 1. Recuperar as fontes

1. Recupere o repositório público `roasmoto-maker/dashboard-wdo` (GitHub ou backup Git externo).
2. Recupere o repositório privado do backend e confira `Código.gs` e `appsscript.json` **sem segredos embutidos**.
3. Recupere a planilha de Trades/Estratégias no Google Sheets ou cópia exportada.
4. Recupere a pasta privada de imagens do Drive ou backup externo.
5. Localize o inventário privado de IDs, proprietários, scripts, implantações e versões; credenciais devem ser restauradas a partir de canal seguro ou regeneradas.

**Se perdeu acesso também ao GitHub ou Google:** utilize o pacote externo criptografado. Sem dados/arquivos exportados previamente, não é possível garantir recuperação integral.

## 2. Validar antes de reconstruir

- Confirme que o frontend abre localmente e que seus arquivos pertencem à versão esperada.
- Compare colunas `Trades` / `Estratégias` com `PROJECT_HANDOFF.md`.
- Confirme a versão funcional do backend antes de qualquer nova implantação.
- Não substituir planilha original nem reexecutar POSTs sem verificar estado atual.
- Cuidado com `sessionStorage`, `localStorage` e imagens locais: parte das preferências e arquivos locais pode não existir num dispositivo novo.

## 3. Restaurar em ambiente separado

1. Faça cópias separadas de planilha e pasta de imagens; registre identificadores no inventário privado.
2. Prepare um projeto Apps Script de teste com o código do backup. Atribua permissões somente após revisão.
3. Configure as propriedades de script exigidas, incluindo `WDO_STRATEGY_TOKEN` e `WDO_STRATEGY_IMAGE_FOLDER_ID`, usando valores gerados ou recuperados por meios seguros. **Não copie os valores para GitHub ou ChatGPT.**
4. Publique uma implantação de **teste**, conecte-a à cópia da planilha e valide leitura/escrita com operações fictícias.
5. Teste Estratégias, links, imagens, anotações, filtros e Análises.
6. Só então substitua/atualize a produção e documente o procedimento concluído.

## 4. Retomar em uma nova conta do ChatGPT

Conecte GitHub e Google Drive em **Configurações → Plugins**, dando acesso somente aos arquivos necessários.

Copie a mensagem:

> Estou retomando o Dashboard WDO. Repositório público: https://github.com/roasmoto-maker/dashboard-wdo . Leia README.md, docs/PROJECT_HANDOFF.md, docs/ARQUITETURA.md, docs/CHANGELOG.md, docs/IMPLANTACAO.md e docs/RECUPERACAO.md. O backend encontra-se em um repositório privado separado. Antes de alterar qualquer código, identifique versões implantadas, diferenças entre fontes e riscos. Não modifique dados de produção nem exponha credenciais. Quero continuar a partir do estado real do sistema.

## 5. Provas de backup

Recomendação: gerar backup dos dados em dias de operação, pacote criptografado semanal e **teste de restauração trimestral**. Isto é um procedimento sugerido; ainda não existe automação de backup garantida. O backup deve conter cópia de trabalho do frontend, histórico Git, backend, dados exportados, imagens e documentação/guia em formato legível offline.

Mantenha também códigos de recuperação de contas em um gerenciador de senhas, **fora** do pacote de documentação e das conversas.

## Fontes

- GitHub: https://docs.github.com/
- Google Apps Script/clasp: https://developers.google.com/apps-script/guides/clasp
