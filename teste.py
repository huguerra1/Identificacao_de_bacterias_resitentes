import os
import numpy as np
import spectral as sp
import matplotlib.pyplot as plt

caminho_hdr='C:/Users/PUC/Documents/rapido/3491B_240506-155911.hdr'

try:
     # 1. Abrir o arquivo ENVI usando o cabeçalho
    img = sp.envi.open(caminho_hdr)

    # ===================================================================
    # 2. LENDO OS METADADOS (informações do .hdr)
    # ===================================================================
    print("✅ Metadados carregados com sucesso!")
    print(f"Dimensões (linhas, colunas, bandas): {img.shape}")
    print(f"Número de linhas (height): {img.nrows}")
    print(f"Número de colunas (width): {img.ncols}")
    print(f"Número de bandas espectrais: {img.nbands}")
    
    # Acessar a lista de comprimentos de onda (se disponível no .hdr)
    # .bands.centers retorna os valores centrais de cada banda
    wavelengths = img.bands.centers
    print(f"Comprimentos de onda (primeiros 5): {wavelengths[:5]} nm")


    # ===================================================================
    # 3. LENDO OS DADOS DA IMAGEM (conteúdo do .raw)
    # ===================================================================
    
    # Opção A: Carregar a imagem inteira na memória (cubo de dados)
    # CUIDADO: Pode consumir muita RAM para imagens grandes!
    cubo_completo = img.load()
    print(f"\nTipo de dado do cubo: {cubo_completo.dtype}")
    print(f"Shape do cubo carregado na memória: {cubo_completo.shape}")

    # Opção B: Ler apenas uma banda específica (mais eficiente)
    # Ler a banda de índice 29 (a 30ª banda, pois a contagem começa em 0)
    banda_30 = img.read_band(29) 
    print(f"\nShape de uma única banda: {banda_30.shape}")

    # Opção C: Ler o espectro de um único pixel (x, y)
    # Pega a assinatura espectral do pixel na linha 100, coluna 50
    espectro_pixel = img[100, 50]
    print(f"\nNúmero de valores no espectro do pixel: {len(espectro_pixel)}")

    # ===================================================================
    # 4. EXEMPLO DE VISUALIZAÇÃO
    # ===================================================================
    
    # Visualizar uma banda em escala de cinza
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(banda_30, cmap='gray')
    plt.title(f'Visualização da Banda 30 ({wavelengths[29]:.2f} nm)')
    plt.colorbar()

    # Plotar a assinatura espectral do pixel
    plt.subplot(1, 2, 2)
    plt.plot(wavelengths, espectro_pixel)
    plt.title('Assinatura Espectral do Pixel (100, 50)')
    plt.xlabel('Comprimento de Onda (nm)')
    plt.ylabel('Reflectância (ou Radiância)')
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()


except FileNotFoundError:
    print(f"❌ Erro: Arquivo não encontrado em '{caminho_hdr}'. Verifique o caminho.")
except Exception as e:
    print(f"❌ Ocorreu um erro inesperado: {e}")