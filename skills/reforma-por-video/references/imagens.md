# Imagens com cara de foto de anúncio

`scripts/cena_lib.py` tem materiais, formas, plantas, luz e câmera. `scripts/moveis.py` tem os móveis. `scripts/casca.py` levanta paredes, vãos, pisos e tetos a partir da mesma geometria da planta, então a imagem nunca contradiz o desenho.

## Receita de fotografia de imóveis

- Lente de 17 a 20 mm, câmera entre 1,20 e 1,35 m do chão.
- Câmera nivelada, para as paredes ficarem retas. Ajuste o enquadramento com `shift` vertical de -0,03 a -0,05, nunca inclinando.
- Posicione a câmera em um canto ou vão, olhando na diagonal ou no eixo do ambiente. Mostre duas paredes e um pouco do teto.
- Luz do dia entrando pela janela mais as luzes da casa acesas. Exposição clara, entre 0,35 e 0,55. À noite, perto de 0,95.
- Ambiente produzido: almofadas, livro, planta, louça na mesa, manta. Poucos objetos por superfície.
- Tire do caminho o que bloqueia a lente (luminária, planta, encosto de cadeira). Fotógrafo faz isso na visita.
- Uma imagem por ambiente, duas quando o cômodo tem dois lados importantes. Para a área externa, dia e noite com a mesma câmera ficam bem com botão de alternar.

## Ritmo de trabalho

| Qualidade | Tamanho | Tempo em 2 núcleos | Para quê |
| --- | --- | --- | --- |
| `t` | 420 x 280 | 10 s | escolher ângulo |
| `p` | 600 x 400 | 30 s | luz, cores, objetos fora do lugar |
| `m` | 900 x 600 | 2,5 min | defeitos pequenos |
| `f` | 1320 x 880 | 4 a 5 min | entrega |

Monte uma folha com várias prévias `t` e corrija tudo de uma vez. Só rode a fila final quando nenhuma prévia tiver defeito. Com placa de vídeo, defina `SC.cycles.device='GPU'`.

A primeira imagem final pronta já pode ir para a pessoa: ela corrige estilo e cor antes de você renderizar o resto.

## Como montar

- `with at(x,y,z,rz):` posiciona. As peças olham para `-y`: use `rz=90` para encostar na parede esquerda (olhando para +x), `-90` na direita e `180` na parede de baixo.
- Parede torta: some o ângulo dela ao `rz`. Veja `sala()` e `terraco()` no exemplo completo.
- `CFG['luminarias']=False` e `teto=False` para a vista de cima. `vista_de_cima()` ajusta a câmera, e `alpha=True` deixa o fundo transparente.
- Rode `quadros_arte.py` na pasta de trabalho para criar os quadros. São desenhos próprios; não use obra, marca ou logotipo de verdade.

## Defeitos que já apareceram

- **Manchas pretas nos cantos:** duas faces no mesmo plano. Encoste as peças sem sobrepor. Acontece muito no pé da porta, entre rodapé, alizar e piso: amplie esse ponto na conferência em `m`.
- **Pia tampada:** o tampo precisa do recorte. Use `tampo()` com o furo e `cub()` dentro dele.
- **Volume que vira parede até o teto:** um elemento baixo (muro, caixa de alvenaria) ficou de fora dos ambientes e entrou nas paredes. Declare em `muretas`.
- **Cores saturadas demais:** o tratamento `AgX` realça. Escolha tons mais cinzas do que os que você quer ver.
- **Louça duplicada no vidro do box:** reflexo forte em ângulo rasante. Use `pane(cor,.12)` no box.
- **Janela escura:** o lado de fora precisa de luz. Use `ceu()` e `luz_janela()` em cada vão.
- **Paisagem falsa na janela:** prefira cortina clara, ou o que aparece no vídeo. Não invente vista.

## Transparência

Escreva na página e na resposta que são simulações 3D feitas a partir da planta. Se a pessoa for usar em anúncio de venda, avise que a imagem precisa ser identificada como projeção.
