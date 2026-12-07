"""Exemplo mínimo de similaridade entre duas imagens binárias de 2 × 2."""
from math import hypot

imagem_a = (1, 0, 0, 1)
imagem_b = (1, 0, 1, 0)

produto = sum(a * b for a, b in zip(imagem_a, imagem_b))
similaridade = produto / (hypot(*imagem_a) * hypot(*imagem_b))
print(f"Similaridade de cosseno: {similaridade:.3f}")
