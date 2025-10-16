# Passo 1 - importar SQL3
import sqlite3

#Passo 2 - importar coneaxao com o banco  
conexao = sqlite3.connect('dados.db')

# Passo 3 -  crriar cursor para executar scripts SQL dentro do banco  
cursor = conexao.cursor()

# Passo 4 - criar tabela 
cursor.execute('''
               
    CREATE TABLE IF NOT EXISTS produtos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        marca VARCHAR(50) NOT NULL,
        modelo VARCHAR(50) NOT NULL,
        ano INTERGER NOT NULL,
        valor DECIMAL 
                )          
                  
                ''')
# Passo 5 inserir dados na tabela 
'''
#cursor.execute(" INSERT INTO produtos('marca', 'modelo', 'ano', 'valor')  VALUES(?,?,?,?)",('honda','Hornet 600', 2010,35000))
cursor.execute(" INSERT INTO produtos('marca', 'modelo', 'ano', 'valor')  VALUES(?,?,?,?)",('BMW','S1000 RR ', 2010,35000))
cursor.execute(" INSERT INTO produtos('marca', 'modelo', 'ano', 'valor')  VALUES(?,?,?,?)",('Hoyal','hunter 350', 2010,35000))
cursor.execute(" INSERT INTO produtos('marca', 'modelo', 'ano', 'valor')  VALUES(?,?,?,?)",('marca A', 'MODELO B ',2000,95000))
cursor.execute(" INSERT INTO produtos('marca', 'modelo', 'ano', 'valor')  VALUES(?,?,?,?)",('MARCA B','MODELO B', 2010,35000))
cursor.execute(" INSERT INTO produtos('marca', 'modelo', 'ano', 'valor')  VALUES(?,?,?,?)",('MARCA C','MODELO C', 2010,35000))
conexao.commit()
conexao.close()
print('dados gravados com sucesso ')
'''
# Passo 6 - Consultar dados na tabela 
consulta = cursor.execute("SELECT * FROM produtos")
for lista in consulta.fetchall():
    print(lista)

print('----------------------')

consulta2 = cursor.execute("SELECT marca, modelo from produtos ")
for lista2 in consulta.fetchall():
    print(f'Marca: {lista2[0]} - modelo : {lista2[1]} ')
# Pasoo 7 - Atualizar
cursor.execute("UPDATE produtos SET modelo = ? WHERE id = ? ", ('xj6 600', '7'))
# importante --^

# Passo 8 - Apagar 
cursor =sqlite3.connect('dados.db')
cursor=conexao.cursor()
cursor.execute("DELETE FROM produtos WHERE marca = ?", ('BMW',))