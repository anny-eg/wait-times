import os
import requests       # para fazer as requisições HTTP
import json           # para manipular o JSON retornado
import time           # para pausas e controle de execução
from datetime import datetime   # para obter hora e data atuais
from github import Github, Auth # para autenticação e envio ao GitHub

# --- PARÂMETROS ---
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
repoGit = "anny-eg/park-queues"
repoDir = datetime.now().strftime("%Y-%m")

# --- AUTENTICAÇÃO ---
auth = Auth.Token(GITHUB_TOKEN)
g = Github(auth=auth)

# --- 1️⃣ Coleta do JSON ---

parks = {'5': 'Epcot', '6': 'Magic Kingdom', '7': 'Hollywood Studios', '8': 'Animal Kingdom', '16': 'Disneyland',
         '17': 'California Adventure', '30': 'Tokyo Disneyland', '275': 'Tokyo DisneySea', '31': 'Disneyland Hong Kong',
         '4': 'Disneyland Paris', '64': 'Islands of Adventure', '65': 'Universal Studios', '334': 'Epic Universe'}

while True:
    agora = datetime.now()
    if agora.strftime("%H:%M") == "00:00":
        while True:
            for parkID in parks.keys():
                url = f"https://queue-times.com/parks/{parkID}/queue_times.json"
                req = requests.get(url)
                reqJSON = req.json()
                nomeArquivo = f"{datetime.now():%Y%m%d_%H%M%S}_{parkID}.json"
                nomeArquivoGithub = f"{repoDir}/{nomeArquivo}"

                # --- 2️⃣ Envia para o GitHub ---
                repo = g.get_repo(repoGit)

                try:
                    repo.create_file(
                        path=nomeArquivoGithub,
                        message=f"Add {nomeArquivo}",
                        content=json.dumps(reqJSON, indent=2),
                        branch="main"
                    )
                    print(f"✅ Arquivo enviado para o GitHub: {nomeArquivoGithub}")
                except Exception as e:
                    print("⚠️ Erro ao enviar para GitHub:", e)
            time.sleep(5 * 60)

    time.sleep(1 * 60)
