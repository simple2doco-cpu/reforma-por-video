# Medir pelo vídeo

O piso cerâmico é uma régua: todas as peças têm o mesmo tamanho e ficam no mesmo plano. Com a posição das juntas em pixels, a homografia converte qualquer ponto do chão em metros.

## Passo a passo

1. Escolha um quadro nítido em que apareçam pelo menos 4 juntas em cada direção. `quadros.py nitido` acha o melhor quadro perto de um tempo.
2. Faça um recorte ampliado com régua: `quadros.py corte video.mp4 t x0 y0 x1 y1 3 saida.jpg`. Leia dois pontos afastados de cada junta, em pixels do quadro original.
3. Monte o `medidas.json` (formato no topo de `medir.py`): juntas numeradas, pontos de canto de parede e de vão no chão, e as distâncias que quer saber.
4. Rode `medir.py`. Resíduo até 0,03 peça é bom. Acima de 0,06, alguma junta foi numerada ou lida errado.
5. Para alturas (janela, porta, teto), preencha `alturas` com um ponto de chão e o pixel na mesma vertical. As duas estimativas de focal devem ficar próximas.

## Tamanho da peça

- Descubra o módulo por algo de tamanho conhecido no mesmo quadro: vão de porta (60, 70 ou 80 cm), bancada (55 a 60 cm de fundo), tijolinho, espelho de tomada (cerca de 12 cm de altura).
- Módulos comuns no Brasil: 31, 33, 35, 41, 45 e 60 cm, já com o rejunte.
- **Cada cômodo pode ter um piso diferente.** Compare as juntas dos dois lados de cada soleira antes de repetir o módulo. Supor que era tudo igual foi o maior erro de medida no projeto que originou esta skill.

## Conferências

- Meça a mesma parede em dois ou três quadros. Diferença acima de meia peça pede releitura.
- Some os cômodos vizinhos e as paredes: o contorno tem de fechar. Paredes internas têm de 10 a 17 cm; externas e com pilar, de 17 a 30 cm.
- Portas devem sair com 60, 70 ou 80 cm. Se saírem com 74, o módulo está errado.
- Ângulos: se as juntas "fogem" da parede, a parede é torta. Desenhe torta e avise, porque marcenaria e pedra dependem disso.

## Sem piso cerâmico

Use rodapé, tacos, forro modular ou azulejo da parede (a homografia vale para qualquer plano). Sem nenhum padrão, estime por portas e móveis, aumente a margem para 15% e diga isso.

## Como dizer a precisão

"Medidas estimadas pelo vídeo, com margem de 5% a 10%. Confirme com trena antes de comprar móveis ou contratar."
