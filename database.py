import mysql.connector

conexao = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Allborg@123",
    database = "Sistema_notas"
)

cursor = conexao.cursor()