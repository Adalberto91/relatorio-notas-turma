# 📝 Relatório de Notas da Turma

Quem é professor sabe: fechar o período calculando média de aluno por aluno, na mão, é tempo que poderia ir para preparar a próxima aula. Este projeto nasceu dessa dor real da minha rotina no SENAI Bahia — uma ferramenta pequena em Python que lê as notas de um CSV e devolve um relatório claro da turma.

## O que ele faz

- Lê um arquivo CSV com `nome,nota1,nota2,nota3`;
- Calcula a média de cada estudante e classifica a situação: **Aprovado** (média ≥ 6), **Recuperação** (≥ 4) ou **Reprovado**;
- Mostra a média geral da turma e quantos foram aprovados;
- Destaca quem precisa de atenção, para eu não deixar ninguém passar despercebido.

Os nomes em `dados_exemplo.csv` são fictícios, só para demonstrar. Nenhum dado real de aluno mora neste repositório.

## Como rodar

Pré-requisito: Python 3.10 ou mais novo. Sem bibliotecas externas.

```bash
git clone https://github.com/Adalberto91/relatorio-notas-turma.git
cd relatorio-notas-turma
python notas.py dados_exemplo.csv
```

Para usar com a sua turma, monte um CSV no mesmo formato e passe o caminho dele. Aceita nota com vírgula ou ponto (`7,5` ou `7.5`).

## Como testar

```bash
python -m unittest
```

## O que eu ensino (e aprendo) com este projeto

- Ler arquivos CSV com a biblioteca padrão, sem depender de nada;
- Separar regra de negócio (`situacao`) da leitura e da apresentação — cada função com um trabalho só;
- Testes com `unittest` para confiar no cálculo;
- Automatizar uma tarefa repetitiva da minha própria profissão: programar também é cuidar do tempo do professor.

## Próximos passos

- [ ] Exportar o relatório em PDF ou HTML;
- [ ] Aceitar pesos diferentes por avaliação;
- [ ] Gráfico simples da distribuição das médias;
- [ ] Interface gráfica simples para quem não usa terminal.

---
Feito por [Adalberto Santana](https://github.com/Adalberto91) · Professor no SENAI Bahia · Full Stack (Java, Python, JavaScript)
