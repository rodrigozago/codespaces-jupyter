"""
Script para baixar dados de focos de incêndio da NASA FIRMS
Dataset: VIIRS NOAA-20 Near Real-Time (últimos 10 dias)
"""
import requests
import os

# URL da API da NASA FIRMS
url = "https://firms.modaps.eosdis.nasa.gov/api/area/csv/8a965232989f26134e6223ba0b5c9582/VIIRS_NOAA20_NRT/world/10"

# Pasta de destino
data_dir = "data"
output_file = os.path.join(data_dir, "fogo.csv")

# Cria a pasta data se não existir
os.makedirs(data_dir, exist_ok=True)

print("Baixando dados de focos de incêndio da NASA FIRMS...")
print(f"URL: {url}")

try:
    # Faz a requisição
    response = requests.get(url, timeout=30)
    response.raise_for_status()  # Levanta exceção se houver erro HTTP
    
    # Salva o conteúdo no arquivo
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(response.text)
    
    print(f"✓ Dataset baixado com sucesso!")
    print(f"✓ Salvo em: {output_file}")
    
    # Mostra algumas estatísticas
    lines = response.text.strip().split('\n')
    print(f"✓ Total de linhas: {len(lines)}")
    if len(lines) > 1:
        print(f"✓ Total de registros: {len(lines) - 1} (excluindo cabeçalho)")
    
except requests.exceptions.RequestException as e:
    print(f"✗ Erro ao baixar o dataset: {e}")
except Exception as e:
    print(f"✗ Erro inesperado: {e}")
