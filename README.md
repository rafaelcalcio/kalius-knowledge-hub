# Kalius Knowledge Hub

**Uma biblioteca pública para pessoas aprenderem a usar IA e para agentes encontrarem o procedimento certo, na hora certa.**

**Link para compartilhar:** https://github.com/rafaelcalcio/kalius-knowledge-hub

**Para quem recebeu este link:** comece em [Primeiros passos](docs/primeiros-passos.md). Você não precisa saber programar, instalar nada ou criar uma conta adicional para ler os guias públicos.

> **Comece aqui.** Não é uma IA nova, nem um instalador universal. Este projeto reúne **40 skills originais** (instruções reutilizáveis) e **70 referências externas** (repositórios, documentação e ferramentas). Uma referência não é uma ferramenta instalada ou auditada. A compatibilidade depende do aplicativo e da versão.

## Kalius AI Operating System

O [protocolo operacional Kalius](docs/KALIUS_OS.md) organiza contexto, seleção de skills, ferramentas, execução, testes e memória. O [benchmark reproduzível](benchmarks/README.md) fornece casos de avaliação; não representa melhoria medida do modelo.

## Entenda em 30 segundos

| Termo | O que significa | Quando usar |
| --- | --- | --- |
| **Skill** | Pasta com `SKILL.md` que ensina um procedimento a uma IA | Quando uma tarefa exige etapas e critérios repetíveis |
| **Prompt** | Pergunta ou ordem com contexto, objetivo e formato | Para orientar uma tarefa específica |
| **MCP** | Protocolo para conectar ferramentas e dados a agentes | Quando a IA precisa consultar ou agir em sistemas externos |
| **Plugin/conector** | Integração distribuída por uma plataforma | Quando o aplicativo já oferece acesso autorizado a serviços |
| **Repositório** | Projeto de código, documentação ou exemplos | Para estudar, comparar ou integrar algo, após revisão |

**Importante:** skills não treinam novamente o modelo; elas fornecem instruções que o agente pode carregar sob demanda. Consulte a [especificação Agent Skills](https://agentskills.io/specification).

## Primeiros passos: escolha seu caminho

### Sou iniciante e quero melhorar minha IA

1. **Aprenda a pedir:** [KS-0038 Engenharia de prompts](skills/engenharia-de-prompts/SKILL.md). Comece com objetivo, contexto, limites e formato.
2. **Ensine a planejar:** [KS-0015 Planejamento antes da execução](skills/planejamento-antes-da-execucao/SKILL.md). Peça etapas, riscos e critérios de conclusão.
3. **Ensine a revisar:** [KS-0014 Autoavaliação criteriosa](skills/autoavaliacao-criteriosa/SKILL.md). Exija evidências e correções, não notas inventadas.
4. **Ensine a escolher:** [KS-0022 Roteador de skills](skills/roteador-de-skills/SKILL.md). A IA deve selecionar apenas o que for necessário.
5. **Pesquise melhorias:** [KS-0037 Descoberta de recursos](skills/descoberta-de-recursos-para-projetos/SKILL.md). Compare alternativas antes de instalar.
6. **Pratique:** use a [trilha guiada para iniciantes](docs/primeiros-passos.md) com exemplos e testes.

**Regra de ouro:** instalar 30 skills não torna uma IA 30 vezes melhor. Comece com uma, teste, e adicione outra apenas quando houver necessidade.

### Sou desenvolvedor ou usuário avançado

- [Índice de todas as skills por área](catalog/areas.md)
- [Catálogo estruturado em JSON](catalog/index.json)
- [Roteador de skills](skills/roteador-de-skills/SKILL.md)
- [Guia para Codex](docs/instalacao-codex.md)
- [Instruções para agentes](AGENTS.md)
- [Pesquisa, seleção e segurança de MCPs e plugins](skills/selecao-segura-de-mcps-e-plugins/SKILL.md)

### Quero encontrar uma ferramenta específica

- **Por área:** [skills de jogos, livros, sites, apps, vendas, leis e mais](catalog/areas.md).
- **Por nome ou ID:** [diretório de 70 fichas individuais](ferramentas/README.md).
- **Por origem:** [70 referências e links externos](catalog/repositorios.md).
- **Por tipo:** [MCPs](ferramentas/mcps.md) · [plugins/conectores](ferramentas/plugins.md) · [método de pesquisa](ferramentas/metodo-de-pesquisa.md).
- **Para aprender progressivamente:** [trilhas](docs/trilhas.md) e [roteiro de aprendizado](docs/roteiro-de-aprendizado.md).

Use a busca do GitHub para procurar um assunto (ex.: `Godot`, `prompt`, `vendas`, `MCP`). Os IDs **KS-0001…KS-0040** identificam skills e **KR-0001…KR-0070** identificam referências.

## Copie este prompt para sua IA

> Consulte https://github.com/rafaelcalcio/kalius-knowledge-hub e leia primeiro README.md, AGENTS.md e catalog/index.json. Meu objetivo é [DESCREVA]. Meu ambiente é [CHATGPT/CODEX/CLAUDE/OUTRO]. Escolha uma skill principal e, se necessário, uma complementar. Leia somente as instruções pertinentes. Explique por que escolheu, quando evitar, requisitos e como validar. Não instale, não conecte contas nem altere arquivos sem autorização. Se não puder acessar o repositório, diga isso e peça o conteúdo relevante; não finja leitura.

## Qualidade e confiança

| Estado | Significado |
| --- | --- |
| **Catalogado** | Link ou guia registrado; não equivale a validação |
| **Revisado documentalmente** | Instruções e riscos inspecionados |
| **Testado** | Execução real com evidência reproduzível |
| **Aprovado para produção** | Compatibilidade, segurança e manutenção verificadas no ambiente-alvo |

**[Critérios para atingir 10/10](docs/criterios-de-qualidade.md)** definem evidências, pesos e pendências. **Não existe nota 10/10 garantida por quantidade de arquivos.** A [auditoria](docs/auditoria-2026-12-20.md) e o [validador](scripts/validate_catalog.py) documentam controles e limitações. GitHub Actions pode executar validações quando habilitado; publicação de um workflow não prova que ele rodou.

## Compartilhe com segurança

O repositório está organizado para **consulta pública**. [Leia como compartilhar, o que é permitido e o estado das licenças](docs/compartilhamento-e-licencas.md). **Ainda não há licença explícita para redistribuir os textos originais**: enviar o link é diferente de copiar e republicar o conteúdo. Os projetos de terceiros mantêm suas próprias licenças.

## Como contribuir e compartilhar

Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes de propor mudanças. Não publique senhas, tokens, dados pessoais, código privado ou material de terceiros sem licença compatível. Os textos originais são distintos das referências externas: **um link não concede direitos de redistribuição**.

[English quickstart](docs/quickstart-en.md) · [Privacidade](docs/privacidade.md) · [Histórico](CHANGELOG.md) · [Referências](catalog/referencias.md)

## Nova skill: eficiência de tokens

- [KS-0040 Kalius Token Efficiency](skills/kalius-token-efficiency/SKILL.md): recuperação seletiva, controle de logs, compactação segura, testes proporcionais e medição de resultados. Não aumenta cotas do provedor; complementa as skills existentes.
