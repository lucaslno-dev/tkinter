import time


def gerar_relatorio(log, progresso, status, config):

    formato = config.get("formato", "")
    abrir_arquivo = config.get("abrir_arquivo", "")

    try:

        log("Iniciando criação do relatório...")
        progresso(0)

        time.sleep(1)

        if formato == "xlsx":
            log("Formato selecionado: Excel")
        else:
            log("Formato selecionado: CSV")

        if abrir_arquivo == True:
            log("O local do arquivo será aberto após a emissão.")
        else:
            log("O local do arquivo não será aberto.")


        log("Conectando ao banco de dados...")
        progresso(20)

        time.sleep(2)


        log("Buscando dados...")
        progresso(40)

        time.sleep(2)


        log("Processando informações...")
        progresso(60)

        time.sleep(2)


        log("Gerando arquivo Excel...")
        progresso(80)

        time.sleep(2)


        log("Salvando arquivo...")
        progresso(95)

        time.sleep(1)


        log("Relatório criado com sucesso!")
        progresso(100)

        status("concluido")


    except Exception as erro:

        log(f"ERRO: {erro}")

        status("erro")