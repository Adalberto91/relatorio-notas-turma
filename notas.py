"""Relatorio de notas da turma.

Le um CSV com nome e notas, calcula a media de cada estudante
e imprime um resumo simples para o professor.
Uso: python notas.py dados_exemplo.csv
"""
import csv
import sys
from statistics import mean

MEDIA_APROVACAO = 6.0


def situacao(media):
    if media >= MEDIA_APROVACAO:
        return "Aprovado"
    if media >= 4.0:
        return "Recuperacao"
    return "Reprovado"


def ler_notas(caminho):
    estudantes = []
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            notas = [float(linha[campo].replace(",", ".")) for campo in ("nota1", "nota2", "nota3") if linha.get(campo)]
            if not notas:
                continue
            media = round(mean(notas), 2)
            estudantes.append({"nome": linha["nome"].strip(), "notas": notas, "media": media, "situacao": situacao(media)})
    return estudantes


def gerar_relatorio(estudantes):
    linhas = ["RELATORIO DA TURMA", "=" * 52]
    for e in sorted(estudantes, key=lambda item: item["nome"]):
        notas = ", ".join(f"{n:.1f}" for n in e["notas"])
        linhas.append(f"{e['nome']:<28} notas: {notas:<18} media: {e['media']:.2f}  {e['situacao']}")
    if estudantes:
        media_geral = mean(e["media"] for e in estudantes)
        aprovados = sum(1 for e in estudantes if e["situacao"] == "Aprovado")
        linhas += ["-" * 52, f"Estudantes: {len(estudantes)} | Media da turma: {media_geral:.2f} | Aprovados: {aprovados}"]
        em_risco = [e["nome"] for e in estudantes if e["situacao"] != "Aprovado"]
        if em_risco:
            linhas.append("Precisam de atencao: " + ", ".join(em_risco))
    return "\n".join(linhas)


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else "dados_exemplo.csv"
    print(gerar_relatorio(ler_notas(caminho)))


if __name__ == "__main__":
    main()
