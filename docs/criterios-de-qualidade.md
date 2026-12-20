# Critérios de qualidade e pendências para nota máxima

**Data:** 2026-12-20. **Escopo:** biblioteca pública Kalius Knowledge Hub.

A nota 10/10 não pode ser atribuída somente porque os arquivos foram publicados. Ela exige evidência de que os critérios relevantes foram atendidos. Este documento separa melhorias verificadas por confirmação de commit de verificações ainda pendentes.

## Rubrica (0 a 10)

| Critério | Peso | Para receber pontuação integral |
| --- | ---: | --- |
| Clareza para iniciantes | 1,5 | README define termos, caminho de aprendizado e exemplos compreensíveis |
| Navegação para pessoas e agentes | 1,5 | Índice por área, JSON, IDs e links internos íntegros |
| Integridade estrutural | 2,0 | Validador passa para todas as skills e referências |
| Qualidade das skills | 2,0 | Frontmatter válido, instruções específicas, exercícios e teste por domínio |
| Qualidade das referências | 1,5 | Fonte, licença, versão, manutenção e riscos conferidos individualmente |
| Compatibilidade e segurança | 1,5 | Provas de conceito em hosts-alvo, permissões mínimas e rollback demonstrados |

## Mudanças publicadas nesta rodada

- README orientado a iniciantes e agentes, com definição de termos e prompt de uso.
- Trilha de aprendizado com exercícios e resultados esperados.
- Catálogo de 39 skills regenerado a partir dos metadados.
- URLs duplicadas de duas referências desambiguadas, preservando IDs.
- Validador estrutural reforçado para nomes, frontmatter, caminhos, referências e arquivos obrigatórios.
- Verificador de links Markdown internos adicionado.
- Workflow atualizado para chamar ambos os verificadores.

## Verificações necessárias antes de declarar 10/10

- [ ] Executar `python scripts/validate_catalog.py` no checkout completo e guardar saída.
- [ ] Executar `python scripts/validate_links.py` no checkout completo e corrigir links quebrados.
- [ ] Confirmar execução bem-sucedida do GitHub Actions para o commit final (consulta ao GitHub não retornou execução confirmada).
- [ ] Validar YAML de todas as skills com parser real e a especificação Agent Skills.
- [ ] Revisar qualidade técnica de cada skill e testar exemplos representativos.
- [ ] Verificar existência, licença, atividade e documentação de cada uma das 70 referências.
- [ ] Reproduzir configurações de MCPs/plugins no host-alvo, com dados sintéticos e acesso mínimo.
- [ ] Corrigir fichas genéricas e incluir comandos específicos somente quando verificados.
- [ ] Confirmar ausência de segredos, informações privadas e código de terceiros sem licença.

## Comandos para o mantenedor

```bash
python scripts/validate_catalog.py
python scripts/validate_links.py
```

Se qualquer comando falhar, não declarar o catálogo validado. Corrigir, repetir e anexar evidência. O status de uma ferramenta só deve mudar de **catalogado** para **testado** após reprodução documentada.

**Estado atual:** melhorias publicadas e parte da consistência verificada por inspeção de metadados via GitHub. A execução integral do CI e a auditoria prática permanecem sem confirmação. Não há base para declarar 10/10 global.

## Evidências da revisão de 20/12/2026

- Verificação remota por API do GitHub: **39 de 39 arquivos SKILL.md** localizados com identificação e frontmatter básico; isso não substitui parser YAML.
- Verificação remota por API do GitHub: **70 de 70 fichas individuais** localizadas com seus IDs.
- Índice JSON inspecionado: **39 skills, 70 referências e nenhuma URL duplicada** após correções.
- 14 skills de domínio receberam procedimentos adicionais específicos; revisão editorial não é prova de funcionamento.
- A consulta de execuções do GitHub Actions não comprovou execução do workflow. O clone local falhou por indisponibilidade de DNS no ambiente de auditoria, portanto não houve execução integral dos scripts.
- **Limite importante:** a presença de arquivos e frontmatter não certifica compatibilidade com todos os hosts; as 70 referências ainda requerem validação de licença, manutenção, configuração e testes práticos.
