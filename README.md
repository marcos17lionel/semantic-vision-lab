# Semantic Vision Lab

Laboratório de visão computacional em Python. O primeiro experimento compara duas imagens binárias de 2 × 2 pela similaridade de cosseno entre seus pixels.

| Linha | Imagem A | Imagem B |
| --- | --- | --- |
| Superior | ⬛ ⬜ | ⬛ ⬜ |
| Inferior | ⬜ ⬛ | ⬛ ⬜ |

Preto vale 1 e branco vale 0. Lendo da esquerda para a direita, os vetores são `(1, 0, 0, 1)` e `(1, 0, 1, 0)`. As duas imagens têm dois pixels pretos cada e compartilham um na mesma posição.

## Reproduzir

Com Python 3.8 ou superior, na raiz do repositório, execute:

```sh
python3 src/main.py
```

Saída: `Similaridade de cosseno: 0.500`. Para experimentar, copie os valores de `imagem_a` para `imagem_b` em [src/main.py](src/main.py) e execute novamente. O resultado passa a 1.000. Use quatro valores por imagem e ao menos um pixel preto em cada uma.

O exemplo usa apenas a biblioteca padrão. Os módulos de SSIM, histogramas e embeddings são estruturas reservadas para estudos futuros.

*English: a minimal, reproducible Python experiment comparing two binary images using pixel-vector cosine similarity.*
