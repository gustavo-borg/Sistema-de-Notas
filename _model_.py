from database import *

def cadastrar_aluno(nome, primeira_nota, segunda_nota):
    try:
        dados = "INSERT INTO alunos (nome, primeira_nota, segunda_nota) VALUES (%s, %s, %s)"
        cursor.execute(dados, (nome, primeira_nota, segunda_nota))
        conexao.commit()

    except Exception as e:
        print(f"Erro ao cadastrar produto! {e}")
        conexao.rollback()

def buscar_aluno(id):
    try:
        cursor.execute("SELECT * FROM alunos WHERE id = %s", (id,) )
        return cursor.fetchone()

    except Exception as e:
        print(f"Erro ao buscar aluno! {e}")
        conexao.rollback()

def lista_alunos():
    try:
        cursor.execute("SELECT * FROM alunos")
        return cursor.fetchall()
    
    except Exception as e:
        print(f"Erro ao listar alunos! {e}")

def media_aluno(id):
    try:
        cursor.execute("SELECT primeira_nota, segunda_nota FROM alunos WHERE id = %s", (id,) )
        resultado = cursor.fetchone()
        media = (resultado[0] + resultado[1]) / 2
        return media
    
    except Exception as e:
        print(f"Erro ao calcular a media do aluno! {e}")
        conexao.rollback()

def alterar_nota(primeira_nota, segunda_nota, id):
    try:
        dados = ("""UPDATE alunos
                    SET primeira_nota = %s, segunda_nota = %s
                    WHERE id = %s
                    """)
        cursor.execute(dados, (primeira_nota, segunda_nota, id) )
        conexao.commit()

    except Exception as e:
        print(f"Erro ao alterar as notas! {e}")
        conexao.rollback()

def deletar_aluno(id):
    try:
        cursor.execute("DELETE FROM alunos WHERE id = %s", (id,) )
        conexao.commit()
        
    except Exception as e:
        print(f"Erro ao deletar aluno! {e}")
        conexao.rollback()