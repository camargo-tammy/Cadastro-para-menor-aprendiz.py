
aprendizes = []

for i in range(1):
    print(f"\n--- Cadastro do Aprendiz {i+1} ---")
    
    nome = input("Qual o nome completo? ")
    idade = input("Qual a idade? ")
    cidade = input("Qual a cidade? ")
    numero_de_telefone = input("Qual o número de telefone para contato?")
    objetivo = input("Fale o por quê de você querer trabalhar conosco?")
    
  
    informacoes_do_aprendiz = {
        'nome': nome,
        'idade': idade,
        'cidade': cidade,
        'numero_de_telefone' : numero_de_telefone,
        'objetivo' : objetivo
    }
    
    aprendizes.append(informacoes_do_aprendiz)

print("\n--- Cadastro Concluído ---")
print("Lista de Aprendizes:")
for aprendiz in aprendizes:
    print(f"Nome: {aprendiz['nome']}, Idade: {aprendiz['idade']}, Cidade: {aprendiz['cidade']}, Número de telefone: {aprendiz['numero_de_telefone']}, Objetivo: {aprendiz['objetivo']}" )

print("\nObrigada por se cadastrar!, assim que avaliarmos te enviaremos uma mensagem.")