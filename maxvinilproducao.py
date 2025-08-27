import os
import shutil
import datetime

# --- Defina os caminhos fixos ---
# Caminho do arquivo .rpo de origem
caminho_origem_rpo = r"C:\TOTVS\p12_maxvinil\Protheus\apo\raul\mycustom.rpo"

# Caminho da pasta onde os arquivos appserver.ini estão localizados
diretorio_ini = r"C:\TOTVS\p12_maxvinil\Protheus\bin"

# --- Lógica de Execução ---

try:
    # 1. Cria um nome de pasta dinâmico com o ano, mes, dia, hora, minuto e segundo atuais
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    nome_pasta_destino = timestamp
    
    # 2. Define o caminho completo da pasta de destino e a cria se ela não existir
    caminho_destino_base = r"C:\TOTVS\p12_maxvinil\Protheus\apo\custom"
    caminho_destino_rpo_dir = os.path.join(caminho_destino_base, nome_pasta_destino)

    print(f"Criando diretório de destino: {caminho_destino_rpo_dir}")
    os.makedirs(caminho_destino_rpo_dir, exist_ok=True)
    
    # 3. Copia o arquivo .rpo para o novo diretório
    print(f"\nCopiando {caminho_origem_rpo} para {caminho_destino_rpo_dir}...")
    shutil.copy2(caminho_origem_rpo, caminho_destino_rpo_dir)
    print("Arquivo .rpo copiado com sucesso!")
    
    # Obtém o nome do arquivo .rpo (ex: "mycustom.rpo")
    nome_rpo = os.path.basename(caminho_origem_rpo)

    # Monta o novo caminho completo do .rpo para a substituição
    novo_caminho_rpo_completo = os.path.join(caminho_destino_rpo_dir, nome_rpo)
    
    print("\nIniciando a alteração dos arquivos appserver.ini...")
    
    # 4. Localiza e itera sobre todos os arquivos na pasta
    for raiz, _, arquivos in os.walk(diretorio_ini):
        for nome_arquivo in arquivos:
            # Verifica se o nome do arquivo é exatamente 'appserver.ini'
            if nome_arquivo.lower() == "appserver.ini":
                caminho_completo_ini = os.path.join(raiz, nome_arquivo)
                
                try:
                    # Lê o conteúdo do arquivo .ini
                    with open(caminho_completo_ini, 'r') as f:
                        conteudo = f.read()
                    
                    # 5. Altera o caminho do RpoCustom
                    linhas = conteudo.splitlines()
                    novo_conteudo = []
                    alterado = False
                    
                    for linha in linhas:
                        # VERIFICAÇÃO FINAL: Checa se a linha começa com "RpoCustom=" E o caminho exato
                        if linha.strip().lower().startswith(r"rpocustom=c:\totvs\p12_maxvinil\protheus\apo\custom"):
                            # Se a validação passar, substitui a linha inteira pelo novo caminho
                            novo_conteudo.append(f"RpoCustom={novo_caminho_rpo_completo}")
                            alterado = True
                        else:
                            novo_conteudo.append(linha)
                    
                    # Escreve o conteúdo modificado de volta no arquivo
                    if alterado:
                        with open(caminho_completo_ini, 'w') as f:
                            f.write("\n".join(novo_conteudo))
                        print(f"  -> {nome_arquivo}: Caminho do RpoCustom alterado.")
                    else:
                        print(f"  -> {nome_arquivo}: Linha 'RpoCustom=' não atende a validação. Nenhuma alteração feita.")
                    
                except Exception as e:
                    print(f"  -> ERRO ao processar {nome_arquivo}: {e}")

    print("\nProcesso de alteração concluído.")

except FileNotFoundError as e:
    print(f"\nERRO: Um dos caminhos especificados não foi encontrado. Verifique: {e.filename}")
except Exception as e:
    print(f"\nOcorreu um erro inesperado: {e}")

# Pausa para o usuário ver as mensagens no console
input("\nPressione Enter para sair...")