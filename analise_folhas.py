import os
import time
from google.cloud import vision

#Instancia o cliente de rede (comunicação HTTPS com vision.googleapis.com)
client = vision.ImageAnnotatorClient()

pasta_imagens = "imagens_teste"

print("= INICIANDO ANÁLISE VIA CLOUD VISION API =\n")

for nome_arquivo in os.listdir(pasta_imagens):
    if not nome_arquivo.lower().endswith(('.png', '.jpg', '.jpeg')):
        continue

    caminho_completo = os.path.join(pasta_imagens, nome_arquivo)

    with open(caminho_completo, "rb") as image_file:
        content = image_file.read()

    image = vision.Image(content=content)

    inicio_req = time.time()

    response = client.label_detection(image=image)

    fim_req = time.time()
    latencia_ms = (fim_req - inicio_req) * 1000

    if response.error.message:
        print(f"Erro na requisição da imagem {nome_arquivo}: {response.error.message}")
        continue

    print(f"Arquivo: {nome_arquivo} | Latência Total: {latencia_ms:.2f} ms")
    print("Resultados (Labels & Confidence Score):")

    for label in response.label_annotations:
        # O score vem de 0.0 a 1.0; multiplica por 100 para porcentagem
        confianca = label.score * 100
        print(f"  - {label.description:<20} | Precisão: {confianca:.2f}%")

    print("-" * 50)