# Dashboard WDO

Diário e dashboard pessoal de trades WDO. Interface web estática em GitHub Pages com integração ao Google Apps Script, Google Sheets e Google Drive.

**Aplicação:** https://roasmoto-maker.github.io/dashboard-wdo/  
**Repositório público:** https://github.com/roasmoto-maker/dashboard-wdo  
**Entrada principal do frontend:** `index.html` (branch `main`).

## Continuidade entre chats — arquitetura híbrida

**Ponto de partida oficial:** [Central de continuidade](docs/CONTINUIDADE.md). Leia primeiro o [checkpoint atual](docs/CHECKPOINT_ATUAL.md) (também em [JSON](docs/CHECKPOINT_ATUAL.json)); em seguida, siga o [protocolo para novos chats](docs/PROTOCOLO_CONTINUIDADE.md). [TESTES](docs/TESTES.md) e [ROADMAP](docs/ROADMAP.md) distinguem entregas aprovadas de tarefas pendentes.

A documentação pública fica no GitHub, a cópia de leitura do checkpoint fica no Google Drive privado, e o Projeto ChatGPT pode receber uma cópia portátil atualizada. **O histórico do chat não é fonte única nem garante recuperação literal de 100% das conversas.**

## Comece por aqui

1. Leia [Handoff para outra IA](docs/PROJECT_HANDOFF.md).
2. Consulte a [Arquitetura](docs/ARQUITETURA.md), o [Histórico de mudanças](docs/CHANGELOG.md) e os [procedimentos de implantação](docs/IMPLANTACAO.md).
3. Para restauração, siga [RECUPERACAO.md](docs/RECUPERACAO.md).
4. Antes de editar, confirme o código no HEAD de `main`, a versão real do Apps Script e os dados atuais do Google Sheets.
5. Proponha alteração, teste, registre em commit e só depois considere a implantação concluída.

## Organização e segurança

- **Este repositório é PÚBLICO:** mantenha aqui somente código frontend e documentação que possa ser divulgada. Nunca adicione senhas, tokens, propriedades do script, operações pessoais exportadas ou backups de imagens.
- O `Código.gs`, o `appsscript.json`, o inventário de implantações e os procedimentos internos precisam ser versionados em um **repositório privado separado** (pendente de preparação pelo proprietário).
- Os trades e o catálogo de estratégias pertencem ao Google Sheets; as imagens de referência vivem no Google Drive e podem manter cópias locais no navegador.
- Este repositório **não** contém o backend nem substitui um backup completo.

**Marco:** Estratégias foi aprovada em testes de usuário em 19/12/2026. Análises está em desenvolvimento. As outras páginas exigem validação específica antes de qualquer declaração de conclusão.

## Regra de manutenção

Toda mudança aprovada deve deixar: **código atualizado + teste documentado + commit + CHANGELOG atualizado + versão de implantação conferida**. Se o backend mudar, registre também a implantação do Apps Script em inventário privado.

A documentação é a memória oficial do projeto; o histórico de qualquer chat é apenas material auxiliar.
