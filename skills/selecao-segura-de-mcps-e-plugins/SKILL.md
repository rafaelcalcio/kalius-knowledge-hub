---
name: selecao-segura-de-mcps-e-plugins
description: "Escolher MCPs e plugins por necessidade, custo, permissões, segurança e manutenção. Use quando quando o agente precisa de dados ou ações externas e integração é justificada."
metadata:
  id: KS-0039
  version: "1.0.0"
---

# Seleção segura de MCPs e plugins

## Diferenças
- **Skill**: procedimento reutilizável e contexto, sem necessariamente conectar sistemas.
- **MCP**: protocolo para ferramentas, dados e ações externas.
- **Plugin**: pacote instalável que pode combinar skills, MCP e outros recursos, dependendo do host.

## Decisão
1. A tarefa exige dados atualizados, ações externas ou autenticação? Se não, prefira skill/prompt local.
2. Existe integração oficial ou plugin já conectado? Prefira-o se tiver menor custo e risco.
3. Confira editor, domínio, código-fonte, licença, atualizações, compatibilidade com host, permissões e documentação.
4. Avalie credenciais: tokens com escopo mínimo, armazenamento seguro, revogação e nenhum segredo em prompts ou commits.
5. Verifique se o servidor lê dados sensíveis, escreve, executa comandos ou acessa rede. Use leitura apenas quando suficiente.
6. Para servidores locais, revise scripts e dependências antes de executar; para remotos, confira domínio, autenticação e política de dados.
7. Teste com dados sintéticos e registre: instalação, autenticação, ferramenta chamada, resultado, erro e rollback.
8. Documente quando usar, quando evitar, custo, manutenção, conflitos e alternativa manual.

## Catálogo inicial
- GitHub MCP: issues, PRs e repositórios; cuidado com permissões de escrita.
- Playwright MCP: testes de interface e navegador; não use com contas reais sem autorização.
- Context7: documentação de bibliotecas; confira versão e fonte.
- MCP Filesystem/Git/Memory: **referências educativas**, não presumir adequação à produção.
- MCP Registry: descoberta de metadados; presença no registro não garante auditoria.

## Critério de aceitação
Uma integração é **recomendada** apenas com compatibilidade e riscos documentados; é **validada** apenas após teste real no ambiente-alvo.

## Segurança e compatibilidade
Respeite instruções superiores, limites de acesso e consentimento. Consulte fontes oficiais e o índice JSON. Guia documental; não implica instalação ou testes.
