from _model_ import *
from  interface import *

while True:
    print(div_simples() )
    print("|" + tittle() + "|" )
    print(div_simples())

    menu = ["01 - Registrar Aluno",
            "02 - Registro de Alunos",
            "03 - Busca de Aluno",
            "04 - Media do Aluno",
            "05 - Editar Nota",
            "06 - Apagar Registro",
            "07 - Sair"]
    
    for linha in menu:
        print("|" + linha.center(30) + "|")
    print(div_simples())

    try:
        op = int(input("Digite uma opção: "))

    except ValueError:
        print("Digite uma opção valida!")
        continue
    
    match op:
        case 1:
            print("\n=Bem Vindo Ao Cadastro De Aluno=\n")

            try:
                nome = input("Digite o nome COMPLETO do aluno(a): ")
                n1 = float(input("Digite a PRIMEIRA nota do aluno: "))
                n2 = float(input("Digite a SEGUNDA nota do aluno: "))
                cadastrar_aluno(nome, n1, n2)
                print("\nAluno Registrado com SUCESSO!\n")

            except Exception as e:
                print(f"\nNÂO foi possivel adicionar este aluno!\n", {e})
                continue

        case 2:
            text = "Registro De Alunos"
            alunos = lista_alunos()
            linhas = []

            for id, nome, primeira_nota, segunda_nota in alunos:
                linha = (f" Registro: {id} | Nome: {nome} | Nota 1: {primeira_nota:.2f} | Nota 2: {segunda_nota:.2f}")
                linhas.append(linha)

            maior = max(len(text), max(len(l) for l in linhas))

            print(f"\n{sep(maior)}")
            print("|" + text.center(maior) + "|")
            print(sep(maior))
           
            for linha in linhas:
                print(f"|{linha.ljust(maior)}|")
                print(sep(maior))

        case 3:
            try:
                key = int(input("\nDigite o registro do aluno: "))
                resultado = buscar_aluno(key)

                if resultado:
                    id, nome, primeira_nota, segunda_nota = resultado
                    std = (f" Registro: {id} | Nome: {nome} | Nota 1: {primeira_nota:.2f} | Nota 2: {segunda_nota:.2f}")

                    bigger = len(std)

                    print(f"{sep(bigger)}")
                    print("|" + std + "|")
                    print(sep(bigger))

            except Exception as e:
                print("Erro ao Buscar Aluno!\n", {e})
                continue

        case 4:
            try:
                key = int(input("\nDigite o registro do aluno: "))
                resultado = buscar_aluno(key)

                if resultado:
                    media = media_aluno(key)

                    id, nome, primeira_nota, segunda_nota = resultado
                    std = (f" Registro: {id} | Nome: {nome} | Media: {media:.2f}")
                    bigger = len(std)

                    print(f"{sep(bigger)}")
                    print("|" + std + "|")
                    print(sep(bigger))

            except Exception as e:
                print("Erro ao buscar aluno!", {e})
                continue

        case 5:
            try:
                key = int(input("Digite o resgistro do aluno que deseja alterar a nota: "))
                resultado = buscar_aluno(key)

                if resultado:
                    id, nome, primeira_nota, segunda_nota = resultado
                    std = (f" Registro: {id} | Nome: {nome} | Nota 1: {primeira_nota:.2f} | Nota 2: {segunda_nota:.2f}")
                    print(f"\nDados => {std}\n")

                    alt = input("Deseja >EDITAR< a nota desse aluno: (S/N)")

                    if alt.upper() == "S":
                        n1 = float(input("\nDigite um valor para a PRIMEIRA nota: "))
                        n2 = float(input("Digite um valor para a SEGUNDA nota: "))
                        alterar_nota(n1, n2, key)

                        print("\nNota alterada com sucesso")
                        print("\nDados => |" + std + "|")

            except Exception as e:
                print("Erro ao Editar nota!", {e})
                continue

        case 6:
            try:
                key = int(input("Digite o registro do aluno que deseja apagar: "))
                resultado = buscar_aluno(key)

                if resultado:
                    id, nome, *_ = resultado
                    std = (f" | Registro: {id} | Nome: {nome} |")

                    print(f"Deseja apagar o registro do aluno(a): {std}")

                    alt = input("Deseja >EXCLUIR< o registro desse aluno: (S/N)")

                    if alt.upper() == "S":
                        deletar_aluno(key)
                        print("Aluno(a) deletado com SUCESSO!")

            except Exception as e:
                print("Erro ao Excluir registro!", {e})
        
        case _:
            print("Volte Sempre!")
            break