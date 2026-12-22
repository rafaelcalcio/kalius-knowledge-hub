# Benchmark Kalius — protocolo v0.1

Este diretório define **casos de avaliação**, não resultados de desempenho. O conjunto inicial é deliberadamente pequeno e não sustenta estimativas gerais de melhoria.

## Como executar
1. Escolha um caso em `tasks.json`; use dados fictícios e o mesmo ambiente.
2. Registre modelo, configuração, data, ferramentas, versões e restrições.
3. Execute sem o protocolo e depois com o protocolo, alternando a ordem entre casos para reduzir viés.
4. Avalie cada saída pela rubrica e registre testes reais, erros, tempo, chamadas e retrabalho.
5. Repita em amostra maior antes de declarar ganho. Nunca invente contagem de tokens indisponível.
6. Armazene resultados localmente e anonimize antes de publicar.

## Interpretação
Acurácia e cumprimento das restrições têm prioridade sobre velocidade. Se a solução mais rápida falhar nos testes, ela não é uma melhoria. A revisão humana deve ser cega quanto ao método sempre que possível.

O validador `scripts/validate_benchmarks.py` verifica a estrutura dos casos, não a qualidade das respostas.
