# Protocolo de continuidade entre chats

Este é o contrato de retomada do projeto Diário de Trades / Dashboard WDO.

## Mensagem padrão para um novo chat

> Estou continuando o projeto **Diário de Trades / Dashboard WDO**. Leia PRIMEIRO a documentação oficial no repositório GitHub `roasmoto-maker/dashboard-wdo`: `docs/CONTINUIDADE.md`, `docs/CHECKPOINT_ATUAL.md`, `docs/CHECKPOINT_ATUAL.json`, `docs/PROJECT_HANDOFF.md`, `docs/TESTES.md`, `docs/ROADMAP.md` e `docs/CHANGELOG.md`. Confira também o `index.html` atual na branch `main` antes de editar. O backend fica em repositório privado separado e não deve ser inferido a partir de resumos. Retome a próxima atividade marcada no checkpoint, preserve Operações e Estratégias aprovadas, não exponha credenciais e não altere produção sem verificação. Informe resumidamente o estado retomado e prossiga com a próxima tarefa.

## Checklist do assistente ao iniciar conversa nova

1. Confirmar acesso ao repositório público, ler checkpoint `.md` e `.json`, handoff, roadmap e testes.
2. Conferir commit HEAD de `main` e se houve alterações desde o checkpoint. Em caso de divergência, **não assumir que o checkpoint é mais recente**; examinar commits.
3. Se a tarefa for backend, acessar repositório privado e comparar com Apps Script implantado. Se faltarem arquivos reais ou acesso, informar limite. Nunca inventar versão ou ID.
4. Se a tarefa usa dados atuais, consultar Google Sheets por conector autorizado, sem copiar dados privados para README ou chats públicos.
5. Declarar em uma frase: página atual, estado dos testes, próximos passos e fontes realmente verificadas.
6. Realizar a tarefa do usuário usando a mesma arquitetura; pedir autorização somente para ação externa necessária não autorizada.
7. Após mudar código, testar, confirmar SHA/commit, verificar publicação quando possível e **atualizar documentação no mesmo ciclo**.
8. Não presumir que um novo chat tenha toda a memória, ou que documentações espelhadas sejam atuais sem cotejar a fonte oficial.

## 🟧 Regra permanente de aviso laranja — fonte do Projeto ChatGPT

Sempre que um chat deste projeto exigir que o proprietário **adicione, substitua ou atualize uma fonte/arquivo de referência do Projeto ChatGPT**, o assistente **DEVE** destacar a ação no corpo da resposta com:

> 🟧 **LARANJA — AÇÃO DO USUÁRIO: ATUALIZAR FONTE DO PROJETO**  
> Arquivo: `Dashboard_WDO_Continuidade_2026-12-19.md` (ou nome/versionamento mais recente).  
> Local: arquivos/fontes do Projeto ChatGPT **Diário de Trades**.  
> Procedimento: substituir a versão anterior pela versão recém-gerada; confirmar quando terminar.

A instrução deve identificar o arquivo, a versão, o motivo e declarar que **essa atualização ainda depende de uma ação manual do usuário**. Não dizer "já atualizei sua fonte do Projeto" sem verificar a operação. O assistente deve atualizar primeiro os documentos oficiais pertinentes, mas isso **não** substitui a atualização do anexo do Projeto.

**Apresentação:** o emoji quadrado laranja 🟧 (ou círculo 🟠) mais título em negrito é obrigatório, inclusive quando a interface não admite cor de texto. Cor tipográfica laranja é complementar quando suportada, não é garantida por arquivos Markdown. Não usar este alerta para mudanças que ficam apenas no GitHub e não exigem substituição da fonte do Projeto.

## Checklist de fechamento de uma etapa

- [ ] Código alterado? Link, SHA do commit e arquivo(s).
- [ ] Backend alterado? Versão real do Apps Script, implantação e rollback em inventário privado.
- [ ] Mudança de dados? Backup antes/depois e readback (sem operações reais em documentação pública).
- [ ] Testes separados: automatizados/simulados vs aprovados em browser pelo usuário.
- [ ] Atualizar `CHECKPOINT_ATUAL.md` e `.json`, `TESTES.md`, `ROADMAP.md`, `CHANGELOG.md`, handoff se arquitetura mudou.
- [ ] Atualizar cópia privada no Drive, se mantida.
- [ ] Concluir com próxima ação inequívoca.

## Precedência de informação (em caso de contradição)

**Código/implantação reais verificados > Dados atuais no Sheets/Drive > Checkpoint mais recente com evidência > Histórico documentado > Chat anterior.** Os níveis medem tipos distintos de verdade; para intenção, exigir decisões e aprovações do usuário.

## Como o ChatGPT Projeto participa

O Projeto do ChatGPT reúne conversas e pode incluir documentos anexados, mas não deve ser usado como único banco de memória. Recomendação: adicionar `CHECKPOINT_ATUAL.md` como arquivo de referência do Projeto (atualizar quando ele mudar); registrar em instruções do Projeto a mensagem padrão acima. O GitHub é a fonte oficial da documentação, e a cópia no ChatGPT pode ficar defasada.

**Não colocar no arquivo do Projeto:** tokens, cookies, senhas, ID de pasta privada sem necessidade, operações pessoais exportadas ou dados de contas.

## Limitações reais

- Não existe garantia automática de 100% de fidelidade literal ao histórico completo de chats.
- O checkpoint garante continuidade somente para fatos registrados e verificados.
- Não existe neste momento agente/scheduler garantindo sincronização em segundo plano.
- A criação de cópia no Drive não substitui backup independente ou controle de versões.
