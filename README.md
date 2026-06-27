# Rastreador de Objeto por Cor

Projeto de visão computacional que detecta e rastreia objetos nas cores **vermelho**, **verde** e **azul** em tempo real usando a webcam.

## Como funciona

1. Captura o vídeo da webcam com OpenCV.
2. Converte cada frame de BGR para o espaço de cor HSV.
3. Aplica máscaras de cor para isolar vermelho, verde e azul.
4. Encontra os contornos de cada máscara e desenha um retângulo + rótulo sobre os objetos detectados (área mínima de 300px).

## Requisitos

- Python 3.8+
- OpenCV (`opencv-python`)
- NumPy

## Instalação

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1      # PowerShell
pip install opencv-python numpy
```

## Uso

```bash
python colorDetection.py
```

Pressione `q` para encerrar a captura.

## Próximos passos

- Permitir cores configuráveis via parâmetros/arquivo de config.
- Adicionar suporte a múltiplas câmeras.
- Extrair lógica repetida (máscara/contorno/retângulo) em uma função reutilizável.
