'''
csv.DictReader(f)
csv.writer(ficheiro)
csv.writerow(lista)
csv.writerow("numero", "nome", "final")

'''

import csv
from pathlib import Path

def classificacao_final():
    pasta = Path(__file__).parent
    alunos = []

    with open(pasta / "alunos.csv", "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [nome.strip() for nome in reader.fieldnames]
        for parts in reader:
            total = (
                0.3 * float(parts["teste1"])
                + 0.3 * float(parts["teste2"])
                + 0.4 * float(parts["projecto"])
            )
            alunos.append({
                "numero": parts["numero"].strip(),
                "nome": parts["nome"].strip(),
                "final": total,
            })

    alunos.sort(key=lambda aluno: aluno["final"], reverse=True)
    for aluno in alunos:
        print(f"{aluno['numero']} - {aluno['nome']} - {aluno['final']:.1f}")

    with open(pasta / "aprovados.csv", "w", encoding="utf-8", newline="") as f_aprovados:
        writer = csv.writer(f_aprovados)
        writer.writerow(["numero", "nome", "final"])
        for aluno in alunos:
            if aluno["final"] >= 9.5:
                writer.writerow([aluno["numero"], aluno["nome"], aluno["final"]])

classificacao_final()