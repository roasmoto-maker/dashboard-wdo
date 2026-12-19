# Arquitetura — Dashboard WDO

Estado documentado em 19/12/2026; validar contra os arquivos e implantações atuais antes de alterar.

## Fluxo de dados

```text
Navegador -> GitHub Pages -> index.html (UI)
     |
     +----> Google Apps Script Web App -> Google Sheets
     |                               +-> aba Trades (21 colunas)
     |                               +-> aba Estratégias (4 colunas)
     |
     +----> Apps Script autenticado -> Google Drive privado (imagens)
     |
     +----> armazenamento local/sessionStorage (cache e preferência de conexão)
```

## Componentes

**Frontend:** `index.html` servido por GitHub Pages, branch `main`. Renderiza páginas de Operações, Estratégias, Análises e outras. Usa estado em memória e armazenamento local para parte da configuração e mídias. A URL do serviço Apps Script é uma configuração do Dashboard, não um segredo a ser publicada em documentação.

**Backend:** `Código.gs` do Google Apps Script, exposto pelo Web App. Faz consultas e gravações nas planilhas, coordena operações de Estratégias e Drive. Versão operacional informada pelo proprietário: v1.8. O código-fonte atual do backend NÃO está versionado neste repositório público; criar cópia fiel em um repo PRIVADO. A versão ativa no Apps Script deve ser confirmada antes de implantar.

**Google Sheets:**
- `Trades`: registros com 21 colunas, descritas em [PROJECT_HANDOFF.md](PROJECT_HANDOFF.md).
- `Estratégias`: `ID`, `Nome`, `Status`, `Dados JSON`.
Os nomes de setup ligam estratégias aos trades; alterações de nomenclatura exigem atenção ao histórico.

**Google Drive:** mantém pasta privada de imagens de Estratégias. O catálogo pode guardar `imageRefs`; o navegador pode guardar `images` locais. Retorno remoto não deve apagar cópias locais válidas; remover imagem local não deve excluir cópia privada do Drive por acidente.

**Autenticação:** propriedades `WDO_STRATEGY_TOKEN` e `WDO_STRATEGY_IMAGE_FOLDER_ID` pertencem ao Apps Script. Nunca registrar valores em commits, capturas públicas ou documentação aberta. A opção de conexão persistente no navegador aumenta a conveniência e requer higiene de segurança.

## Camada de continuidade (implantada parcialmente)

```text
Novo chat no Projeto ChatGPT
        |
        v
GitHub público /docs/CONTINUIDADE.md
        |
        +--> CHECKPOINT_ATUAL.md / .json (estado, status, próxima ação)
        +--> PROJECT_HANDOFF.md / TESTES.md / ROADMAP.md / CHANGELOG.md
        |
        +--> Repo privado dashboard-wdo-interno (backend; cópia fiel ainda pendente)
        +--> Google Drive privado (espelho do checkpoint; não substitui o GitHub)
        +--> Código frontend HEAD + Apps Script implantado + Sheets/Drive reais
```

Uma fotografia estática do checkpoint pode ser anexada aos arquivos do Projeto ChatGPT para acelerar a recuperação; anexar ou atualizar essa cópia requer ação explícita do usuário. A documentação oficial é versionada no GitHub. **O espelho Drive foi criado; atualização automática entre GitHub, Drive e ChatGPT ainda não está configurada.** Não assumir sincronização contínua.

## Política de versionamento

- Interface: commit Git no repositório público.
- Backend: commit em repositório privado + número/identificador da implantação do Web App.
- Dados: backups do Sheets, separados do código.
- Imagens: cópia recuperável da pasta Drive.
- Documentação: update do handoff/changelog na mesma entrega que altera comportamento.
- Backups independentes: cópia criptografada fora do Google Drive/GitHub; testar recuperação periodicamente.

## Riscos e limites

1. Perder a conta Google impede acessar a planilha/Drive/App Script sem backup externo ou transferência prévia.
2. Perder a conta GitHub impede administrar a publicação sem outro proprietário ou cópia Git.
3. Um README e um histórico de chat não substituem o `Código.gs` real.
4. Não guardar dados financeiros pessoais em repositório público.
5. Antes de qualquer correção, confirmar diferenças entre código publicado, Apps Script implantado e dados reais.

## Fontes oficiais

GitHub: https://docs.github.com/  
Apps Script e clasp: https://developers.google.com/apps-script/guides/clasp
