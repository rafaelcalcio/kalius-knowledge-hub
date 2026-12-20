# Método de pesquisa de ferramentas utilizadas por especialistas

## Fontes e hierarquia
1. **Documentação oficial e repositório do mantenedor:** capacidades, licença, releases, requisitos, segurança.
2. **GitHub:** issues, PRs, atividade recente, testes, dependências, scripts e sinais de manutenção.
3. **Google e buscadores:** descobrir alternativas e versões; validar cada afirmação na fonte primária.
4. **Reddit:** problemas reais, relatos de usuários e trade-offs; relatos não são benchmarks nem prova de segurança.
5. **YouTube:** demonstração de fluxo e ergonomia; conferir data, versão e links originais. Um vídeo não substitui documentação.
6. **TikTok e outras redes:** descoberta inicial; não confiar em cortes curtos para comandos, permissões ou desempenho.

## Consultas reutilizáveis
- `site:github.com [domínio] agent skill SKILL.md maintained`
- `site:github.com [ferramenta] MCP server releases security`
- `site:reddit.com [ferramenta] issues review alternatives`
- `site:youtube.com [ferramenta] setup walkthrough [ano]`
- `[ferramenta] official documentation compatibility [versão]`

## Rubrica de triagem (0 a 10)
- Adequação ao objetivo: 0–3.
- Evidência de manutenção e documentação: 0–2.
- Segurança e permissões: 0–2.
- Compatibilidade e custo: 0–2.
- Reprodutibilidade: 0–1.

Uma nota é **avaliação**, não fato. Se faltarem dados, marque como **não avaliado**, não atribua zero ou dez arbitrariamente. Estrelas e views são indicadores de interesse, não garantia.

## Registro mínimo
ID estável, categoria, URL, autor, função, quando usar/evitar, instalação por host, exemplo, riscos, licença, versão, data de consulta, status de teste, alternativas e links para evidências.

## Política de atualização
Revalidar antes de instalar, ao mudar versão, após incidentes de segurança ou quando a documentação divergir da ferramenta. Não duplicar conteúdo do fornecedor: apontar para a fonte e documentar aprendizados próprios.
