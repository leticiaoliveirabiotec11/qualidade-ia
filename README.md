# Qualidade + IA: devoluções e classificação automática de reclamações

Projeto de portfólio de **Letícia Oliveira**, Analista de Qualidade e Processos e aluna do MBA em Data Science, IA e Analytics (USP/Esalq).

Na minha rotina de Qualidade, acompanho devoluções e reclamações de clientes para encontrar causas e priorizar ações. Aqui mostro esse raciocínio em Python e acrescento uma etapa de **inteligência artificial**: um modelo que lê o texto da reclamação e sugere sozinho a categoria, para agilizar a triagem que hoje é manual.

> ⚠️ **Os dados são fictícios**, gerados pelo script `gerar_dados.py` para imitar uma distribuidora têxtil. Nenhum registro é real.

## O que o projeto responde

| Pergunta | Resultado |
|---|---|
| Quais motivos concentram as devoluções? | 3 motivos somam ~65% (Pareto): defeito no tecido, metragem incorreta e cor divergente |
| As ações de melhoria funcionaram? | As devoluções caíram ~47% do 1º semestre para o último trimestre |
| Algum fornecedor se destaca? | O Fornecedor B responde por ~34% das devoluções |
| A IA consegue classificar reclamações? | Acertou ~95% das reclamações de teste, com nível de confiança para revisão humana |

## Como a IA funciona

1. **TF-IDF** transforma cada reclamação em números, dando peso às palavras que diferenciam as categorias.
2. **Regressão logística** aprende, com reclamações já classificadas, a categoria mais provável de uma reclamação nova.
3. O modelo devolve também a **confiança** da previsão: casos com confiança baixa vão para revisão de uma pessoa.

## Arquivos

- `analise_qualidade_ia.ipynb`: notebook com a análise completa, gráficos e o modelo
- `gerar_dados.py`: gera os dados fictícios
- `devolucoes.csv` e `reclamacoes.csv`: dados fictícios de devoluções e de reclamações em texto

## Como rodar

```bash
pip install -r requirements.txt
python gerar_dados.py
jupyter notebook analise_qualidade_ia.ipynb
```

## Ferramentas

Python · pandas · matplotlib · seaborn · scikit-learn

## Contato

[LinkedIn](https://www.linkedin.com/in/leticiaoliveira11/) · leticiaoliveira.biotec11@gmail.com
