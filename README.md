# Kalius Knowledge Hub

**Compartilhe:** https://github.com/rafaelcalcio/kalius-knowledge-hub — biblioteca pública de skills e referências para aprender e orientar agentes de IA.

Biblioteca de skills para pessoas e agentes de IA. Cada guia explica **quando usar, quando não usar, como praticar e como conferir o resultado**. A biblioteca não instala nada sozinha.

## Navegação ampliada

- [Skills organizadas por área](catalog/areas.md) — planejamento, autoavaliação, aprendizado, agentes, pesquisa, jogos, arte e qualidade.
- [Repositórios e fontes para aprender](catalog/repositorios.md) — diretório de links externos com limites e procedimento de avaliação.
- [Roteiro de aprendizado e prompt para IA](docs/roteiro-de-aprendizado.md).
- [Catálogo completo em JSON](catalog/index.json): 39 skills e 70 referências catalogadas em 20/12/2026.

**Roteamento inteligente:** [KS-0022 — Roteador de Skills](skills/roteador-de-skills/SKILL.md) define como escolher a skill certa, quando não usar skills e como validar a escolha.

**Novidades:** [Pesquisa de recursos](skills/descoberta-de-recursos-para-projetos/SKILL.md) · [Engenharia de prompts](skills/engenharia-de-prompts/SKILL.md) · [Seleção de MCPs e plugins](skills/selecao-segura-de-mcps-e-plugins/SKILL.md).

## Guias práticos de ferramentas

- [70 fichas individuais: como avaliar, aprender e usar cada referência](ferramentas/README.md)
- [MCPs: arquitetura e uso seguro](ferramentas/mcps.md)
- [Plugins e conectores: quando utilizar](ferramentas/plugins.md)
- [Pesquisa profissional em GitHub, Google, Reddit e YouTube](ferramentas/metodo-de-pesquisa.md)

## Por onde começar

- **Quero aprender:** escolha uma [trilha](docs/trilhas.md) e faça um exercício com dados fictícios.
- **Quero resolver um problema:** consulte o [catálogo](catalog/README.md). Procure pelo sintoma, não pelo nome de uma ferramenta.
- **Quero dar o catálogo à minha IA:** abra [AGENTS.md](AGENTS.md) e use o [Kalius Mentor](skills/kalius-mentor/SKILL.md). Dê um objetivo, o ambiente e a evidência esperada.
- **Quero curar fontes ou contribuir:** leia [CONTRIBUTING.md](CONTRIBUTING.md) e [privacidade e procedência](docs/privacidade.md).

| Problema | Leia primeiro |
| --- | --- |
| A pessoa não sabe por onde começar ou quer aprender um procedimento. | [KS-0001](skills/kalius-mentor/SKILL.md) |
| A decisão depende de versões, regras ou comportamento que pode ter mudado. | [KS-0002](skills/pesquisa-verificavel/SKILL.md) |
| É hora de publicar código, documentação ou um catálogo público. | [KS-0003](skills/publicacao-segura/SKILL.md) |
| Existe uma alteração de cena, input, save ou exportação a validar. | [KS-0004](skills/qa-godot/SKILL.md) |
| Há prosa longa a revisar ou uma cena com revelação e consequência. | [KS-0005](skills/revisao-narrativa/SKILL.md) |
| Etapas independentes têm critérios verificáveis e a delegação pode economizar trabalho. | [KS-0006](skills/orquestracao-de-agentes/SKILL.md) |

**Validação do catálogo:** execute `python scripts/validate_catalog.py` (Python 3.10+). O workflow em [.github/workflows/validate.yml](.github/workflows/validate.yml) também verifica mudanças quando o GitHub Actions estiver habilitado. Veja [instalação e teste no Codex](docs/instalacao-codex.md) e [auditoria documental](docs/auditoria-2026-12-20.md).

**Teste rápido:** peça ao mentor: “Quero publicar um guia técnico sem levar os arquivos do projeto. Me ensine a verificar o que pode ser publicado, usando só um exemplo fictício.” A resposta deve recomendar KS-0003, explicar a diferença entre referência e cópia e propor uma etapa de verificação concreta.

## Escopo público

Os guias são textos originais de caráter geral. Os itens de terceiros são links, não cópias. Não publicamos arquivos, caminhos, nomes de projetos, manuscritos, credenciais ou histórico de repositórios privados. Compatibilidade e execução devem ser verificadas separadamente.

[English quickstart](docs/quickstart-en.md) · [Índice JSON](catalog/index.json) · [Referências](catalog/referencias.md) · [Histórico](CHANGELOG.md) · [Escopo do inventário](docs/escopo-do-inventario.md)
