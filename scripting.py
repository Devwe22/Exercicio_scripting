# Python | Scripting 

# Google Colab



import os
import time
import json
from random import random
from datetime import datetime
import requests

URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4392/dados'

def extracao_dados():
    
    try:
        response = requests.get(url=URL)
        response.raise_for_status()
    except requests.HTTPError as exc:
        print("Dado não encontrado, continuando.")
        cdi = None
    except Exception as exc:
        print("Erro, parando a execução.")
        raise exc
    else:
        dado = json.loads(response.text)[-1]['valor']

    for _ in range(0, 10):
        data_e_hora = datetime.now()
        data = datetime.strftime(data_e_hora, '%Y/%m/%d')
        hora = datetime.strftime(data_e_hora, '%H:%M:%S')
        cdi = float(dado) + (random() - 0.5)

        if os.path.exists('./taxa-cdi.csv') == False:
            with open(file='./taxa-cdi.csv', mode='w', encoding='utf8') as fp:
                fp.write('data,hora,taxa\n')

        with open(file='./taxa-cdi.csv', mode='a', encoding='utf8') as fp:
            fp.write(f'{data},{hora},{cdi}\n')
        time.sleep(1)
    print("Sucesso na extração.")

if __name__ == '__main__':
    extracao_dados()
    
    
    import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def visualizacao_dados(nome_grafico="grafico_cdi"):
    
    df = pd.read_csv('./taxa-cdi.csv')

    plt.figure(figsize=(10, 6))
    grafico = sns.lineplot(x=df['hora'], y=df['taxa'])
    _ = grafico.set_xticklabels(labels=df['hora'], rotation=90)
    plt.title('Taxa CDI ao Longo do Tempo')
    plt.xlabel('Hora')
    plt.ylabel('Taxa CDI')
    plt.tight_layout()
    
    plt.savefig(f"{nome_grafico}.png")
    print(f"Gráfico salvo como {nome_grafico}.png")

    plt.show()



import os
import time
import json
from random import random
from datetime import datetime
import requests
import csv
from sys import argv
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4392/dados'

def extracao_dados():
    try:
        response = requests.get(url=URL)
        response.raise_for_status()
    except requests.HTTPError as exc:
        print("Dado não encontrado, continuando.")
        cdi = None
    except Exception as exc:
        print("Erro, parando a execução.")
        raise exc
    else:
        dado = json.loads(response.text)[-1]['valor']

    for _ in range(0, 10):
        data_e_hora = datetime.now()
        data = datetime.strftime(data_e_hora, '%Y/%m/%d')
        hora = datetime.strftime(data_e_hora, '%H:%M:%S')
        cdi = float(dado) + (random() - 0.5)

        if os.path.exists('./taxa-cdi.csv') == False:
            with open(file='./taxa-cdi.csv', mode='w', encoding='utf8') as fp:
                fp.write('data,hora,taxa\n')

        with open(file='./taxa-cdi.csv', mode='a', encoding='utf8') as fp:
            fp.write(f'{data},{hora},{cdi}\n')
        time.sleep(1)
    print("Sucesso na extração.")

def visualizacao_dados(nome_grafico):
    df = pd.read_csv('./taxa-cdi.csv')

    plt.figure(figsize=(10, 6))
    grafico = sns.lineplot(x=df['hora'], y=df['taxa'])
    _ = grafico.set_xticklabels(labels=df['hora'], rotation=90)
    plt.title('Taxa CDI ao Longo do Tempo')
    plt.xlabel('Hora')
    plt.ylabel('Taxa CDI')
    plt.tight_layout()
    grafico.get_figure().savefig(f"{nome_grafico}.png")
    print(f"Gráfico salvo como {nome_grafico}.png")

if __name__ == '__main__':
    if len(argv) < 2:
        print("Uso: python analise.py <nome-do-grafico>")
    else:
        extracao_dados()
        visualizacao_dados(argv[1])
