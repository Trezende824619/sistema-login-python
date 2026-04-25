usuarios = []

# --- CARREGAR DADOS INICIAIS ---
try:
    with open('usuarios.txt', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            dados = linha.strip().split(',')
            if len(dados) == 2:
                nome, senha = dados
                usuarios.append({'nome': nome, 'senha': senha})
except FileNotFoundError:
    # Se o arquivo não existir ainda, não tem problema
    pass

# --- LOOP PRINCIPAL DO SISTEMA ---
while True:
    print('\n=== SISTEMA DE LOGIN ===')
    print('1 - Cadastrar')
    print('2 - Fazer login')
    print('3 - Sair')

    opcao = input('\nEscolha uma opção: [1, 2 ou 3] ')

    # OPÇÃO 1: CADASTRO
    if opcao == '1':
        nome = input('Nome para cadastro: ')
        senha = input('Senha para cadastro: ')

        existe = False
        for usuario in usuarios:
            if usuario['nome'] == nome:
                existe = True
                break

        if existe:
            print('❌ Erro: Usuário já cadastrado!')
        else:
            # Salva na memória (lista)
            usuarios.append({'nome': nome, 'senha': senha})
            # Salva no arquivo (permanente)
            with open('usuarios.txt', 'a', encoding='utf-8') as arquivo:
                arquivo.write(f'{nome},{senha}\n')
            print('✅ Usuário cadastrado com SUCESSO!')

    # OPÇÃO 2: LOGIN
    elif opcao == '2':
        nome_login = input('Nome: ')
        senha_login = input('Senha: ')
        encontrado = False

        for usuario in usuarios:
            if usuario['nome'] == nome_login and usuario['senha'] == senha_login:
                print(f'\n🔓 Bem-vindo, {nome_login}! Login realizado com SUCESSO!')
                encontrado = True
                break

        if not encontrado:
            print('❌ Nome ou Senha INCORRETOS!')

    # OPÇÃO 3: SAIR
    elif opcao == '3':
        print("Saindo do sistema... Até logo!")
        break

    else:
        print("⚠️ Opção inválida! Tente 1, 2 ou 3.")
