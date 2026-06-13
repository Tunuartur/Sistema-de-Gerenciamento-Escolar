print("=" * 50)
print("   SISTEMA DE GERENCIAMENTO ESCOLAR (SGE)")
print("        Módulo: Fechamento de Notas")
print("=" * 50)

nome_aluno = input("\nNome do Aluno       : ")
cod_disciplina = input("Código da Disciplina: ")


avaliacoes = ["P1", "P2", "PD", "Pp1", "Pp2", "Pp3"]
notas = []

print("\n--- Informe as notas das avaliações (0 a 10) ---")

for avaliacao in avaliacoes:
    while True:
        try:
            nota = float(input(f"  Nota {avaliacao}: "))
            if 0 <= nota <= 10:
                notas.append(nota)
                break
            else:
                print("   Nota inválida! Digite um valor entre 0 e 10.")
        except ValueError:
            print("   Entrada inválida! Digite somente números.")


p1, p2, pd, pp1, pp2, pp3 = notas
media_final = (p1 + p2 + pd + pp1 + pp2 + pp3) / 6


if media_final >= 6.0:
    situacao = "APROVADO"
    mensagem = "Aluno Aprovado"
elif media_final >= 4.0:
    situacao = "RECUPERAÇÃO"
    mensagem = "Aluno em Recuperação"
else:
    situacao = "REPROVADO"
    mensagem = "Aluno Reprovado"


print("\n" + "=" * 50)
print("              BOLETIM FINAL")
print("=" * 50)
print(f"  Aluno       : {nome_aluno}")
print(f"  Disciplina  : {cod_disciplina}")
print("-" * 50)
print(f"  P1          : {p1:.1f}")
print(f"  P2          : {p2:.1f}")
print(f"  PD          : {pd:.1f}")
print(f"  Pp1         : {pp1:.1f}")
print(f"  Pp2         : {pp2:.1f}")
print(f"  Pp3         : {pp3:.1f}")
print("-" * 50)
print(f"  Média Final : {media_final:.2f}")
print(f"  Situação    : {situacao}")
print(f"\n  >> {mensagem} <<")
print("=" * 50)

input("\nPressione Enter para sair...")