# MCPs: guia operacional de seleção, instalação e teste

## Arquitetura básica
Um **cliente/host** (Codex, Claude Code, IDE compatível) se conecta a um **servidor MCP**, que oferece ferramentas, recursos e prompts. O servidor pode ser local (stdio) ou remoto (HTTP). O host controla descoberta, autorização e apresentação; um servidor não deve receber acesso amplo por padrão.

## Fluxo correto
1. Identifique a lacuna: documentação, GitHub, navegador, arquivos, banco, memória ou busca.
2. Confirme suporte MCP do host e transporte aceito na versão atual.
3. Procure fonte primária e registro; compare alternativas e custos.
4. Revise código e comandos de instalação, autenticação, permissões, rede e dados enviados.
5. Configure **apenas** o servidor necessário, com versões fixadas e escopos mínimos; segredos fora do repositório.
6. Confirme ferramentas descobertas e teste primeiro leitura com dados fictícios.
7. Teste erro previsível, revogação e desligamento; registre logs.
8. Só depois habilite escrita, com confirmação por ação quando necessário.

## Exemplos de escolha
| Recurso | Use para | Não use para |
|---|---|---|
| GitHub MCP | Issues, PRs, repositórios e CI autorizados | Dar escrita ampla em todos os repositórios |
| Playwright MCP | Navegar e testar interface real | Tarefas sem necessidade de navegador |
| Context7 | Consultar documentação de bibliotecas e versões | Tratar documentação recuperada como garantia de correção |
| Filesystem MCP (referência) | Aprender operações com diretórios permitidos | Expor pasta pessoal inteira |
| Git MCP (referência) | Aprender inspeção e manipulação de histórico Git | Substituir revisão e backups de projetos críticos |
| Memory MCP (referência) | Experimentar memória estruturada | Guardar segredos ou dados sensíveis sem controle |
| Sequential Thinking (referência) | Estudar ferramentas de raciocínio estruturado | Presumir que aumenta precisão automaticamente |

## Fontes primárias
- [Documentação MCP](https://modelcontextprotocol.io/)
- [MCP Registry](https://registry.modelcontextprotocol.io/)
- [Servidores de referência](https://github.com/modelcontextprotocol/servers)
- [GitHub MCP](https://github.com/github/github-mcp-server)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Context7](https://github.com/upstash/context7)

## Teste de aceitação
O host descobre o servidor; operação somente leitura retorna dado esperado; erro e revogação são controláveis; nenhuma credencial aparece em logs ou commits; custo e compatibilidade estão documentados.

**Importante:** servidores de referência MCP são educativos; não são automaticamente adequados à produção.
