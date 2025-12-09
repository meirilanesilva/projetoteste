cargo = "visitante"

status = True


if cargo == "administrador" and status:
    print("Acesso Total ao Sistema.")
elif cargo == "usuario" and status:
    print("Acesso Limitado: Módulos de Manutenção.")
elif cargo == "visitante" and status:
    print("Acesso Somente Leitura.")
else:
    print("Acesso Negado")






