# Continuidade oficial — Dashboard WDO

**Ponto de entrada para qualquer novo chat:** este arquivo. Atualizado em 2026-12-19.

## Leitura obrigatória (nesta ordem)

1. [CHECKPOINT_ATUAL.md](CHECKPOINT_ATUAL.md): o que é verdade hoje, status das páginas e ação seguinte.
2. [CHECKPOINT_ATUAL.json](CHECKPOINT_ATUAL.json): versão estruturada, consumível por sistemas de automação.
3. [PROJECT_HANDOFF.md](PROJECT_HANDOFF.md): contexto técnico e decisões preservadas.
4. [ARQUITETURA.md](ARQUITETURA.md) e [IMPLANTACAO.md](IMPLANTACAO.md): limites, integrações e publicação.
5. [TESTES.md](TESTES.md): o que o usuário aprovou e o que ainda precisa ser testado.
6. [ROADMAP.md](ROADMAP.md): sequência de desenvolvimento.
7. [CHANGELOG.md](CHANGELOG.md): histórico de decisões, commits e entregas.
8. [PROTOCOLO_CONTINUIDADE.md](PROTOCOLO_CONTINUIDADE.md): regras para troca de chat e atualização dos checkpoints.
9. [RECUPERACAO.md](RECUPERACAO.md): recuperação quando há perda de acesso ou arquivos.

## Fontes e prioridade

| Fonte | Autoridade | Observação |
| --- | --- | --- |
| GitHub público, branch `main`, `index.html` | Código frontend | Confirmar HEAD antes de qualquer edição; GitHub Pages pode publicar com atraso. |
| GitHub privado `dashboard-wdo-interno` | Destino designado para backend | **Ainda não contém cópia fiel validada de `Código.gs` e `appsscript.json`** (pendência). |
| Google Apps Script implantado | Backend em produção | Conferir editor, versão implantada, permissões e logs; não presumir que o Git reflita a implantação. |
| Google Sheets privado | Trades e catálogo Estratégias | Dado real; não copiar operações para o GitHub público. |
| Google Drive privado | Imagens e documentação de backup | Identificadores e permissões exigem verificação separada. |
| Documentação deste diretório | Decisões, testes e próxima ação | Atualizar junto com qualquer entrega que altere comportamento. |
| Histórico de chat / memória | Auxiliar | Pode estar incompleto; nunca usar isoladamente como fonte técnica. |

## Política de publicação e segurança

O repositório `dashboard-wdo` é **público**. Publicar somente documentação sem segredos nem dados financeiros pessoais. Nunca colocar no Git, no checkpoint, no Google Doc de continuidade ou em mensagens valores de Script Properties, cookies, tokens, IDs privados desnecessários, senhas, dados da aba Trades ou backups das imagens. Citar nomes de propriedades é permitido; jamais seus valores.

## 🟧 Atualizações da fonte do Projeto ChatGPT

A cópia portátil anexada ao Projeto ChatGPT **não é atualizada automaticamente** quando GitHub ou Google Drive mudam. Se for necessário substituí-la, toda orientação do assistente deve trazer o aviso visível **🟧 LARANJA — AÇÃO DO USUÁRIO: ATUALIZAR FONTE DO PROJETO**, indicando o arquivo novo e a ação manual em Projeto **Diário de Trades → Fontes/Arquivos**. Consulte a regra completa em [PROTOCOLO_CONTINUIDADE.md](PROTOCOLO_CONTINUIDADE.md#-regra-permanente-de-aviso-laranja--fonte-do-projeto-chatgpt).

## Nova conversa

Copiar o texto de [PROTOCOLO_CONTINUIDADE.md](PROTOCOLO_CONTINUIDADE.md#mensagem-padrão-para-um-novo-chat). Mesmo que o novo chat tenha acesso ao Projeto ChatGPT, solicitar expressamente que reabra o checkpoint e confirme os arquivos atuais antes de editar.

**Atenção:** a documentação torna a continuidade auditável e muito mais fiel, mas não garante reconstruir literalmente 100% de todas as mensagens antigas. O objetivo é preservar **100% das informações necessárias para continuar com segurança**, registrando-as antes da troca de conversa.
