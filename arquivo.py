import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
 
url = 'https://bvsms.saude.gov.br/bvs/saudelegis/saes/2022/prc0001_31_03_2022.html'
 
 
response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')
 
 
paragrafos = soup.find_all('p')
 
 
titulo_tabela = "ANEXO LV"
paragrafo_titulo = None
 
for p in paragrafos:
    if p.get_text().strip().startswith(titulo_tabela):  # Verifica ANEXO LV
        paragrafo_titulo = p
        break
 
 
dados = []
 
if paragrafo_titulo:
   
    tabela = paragrafo_titulo.find_next('table')
   
    if tabela:
       
        for tr in tabela.find_all('tr')[2:]:  # (cabeçalho)
            cols = tr.find_all('td')
            if len(cols) > 1:
                nome_agravo = cols[0].get_text(strip=True)
                codigo_cid = cols[1].get_text(strip=True)
                dados.append([nome_agravo, codigo_cid])
 
 
if dados:
   
    df = pd.DataFrame(dados, columns=["Nome da Doença ou Agravo", "Código CID"])
   
    # data
    data_atual = datetime.now().strftime("%Y-%m-%d")
    nome_arquivo = f"tabela_doencas_{data_atual}.csv"
   
    # Salvar como CSV com cabeçalho
    df.to_csv(nome_arquivo, index=False, header=True)
    print(f"Tabela salva como {nome_arquivo}")
else:
    print("Nenhum dado encontrado.")
 