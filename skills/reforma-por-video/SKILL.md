---
name: reforma-por-video
description: Transforma o vídeo ou as fotos de um imóvel em um projeto de reforma completo, com planta baixa atual medida pelas cerâmicas do piso, plano de demolir e construir, nova planta mobiliada, imagens 3D com cara de foto de anúncio, orçamento separado em obra, material e móveis com preços da cidade, e uma página HTML com tudo. Use sempre que a pessoa mandar vídeo ou fotos de apartamento, casa ou sala comercial e pedir planta baixa, ideia de reforma, integrar ambientes, layout com móveis, "como ficaria", antes e depois ou custo da obra, mesmo que peça só uma dessas partes. Também serve quando ela já tem a planta e quer só a proposta, as imagens ou o orçamento.
---

# Reforma por vídeo

Do vídeo da visita até uma página com planta atual, nova planta, imagens e orçamento. Os scripts já resolvem desenho, 3D, contas e página. O seu trabalho é olhar bem o imóvel, medir com cuidado e projetar como arquiteto.

Escreva tudo no idioma da pessoa. Se ela pedir só uma parte, faça só aquela parte.

## O que entregar

1. **Planta atual** com cômodos, áreas, portas, janelas e cotas principais.
2. **Proposta de reforma**: o que sai, o que entra e por quê.
3. **Nova planta mobiliada**, na mesma escala, mais o desenho de demolir e construir.
4. **Imagens** de cada ambiente reformado.
5. **Orçamento** linha por linha, em colunas de obra, material e móveis.
6. **Página HTML** que junta tudo e funciona no celular.

## Antes de começar

- Rode `bash scripts/instalar.sh`. Ele instala `bpy` (Blender sem interface) e as outras bibliotecas. Se o `bpy` não instalar, avise que as imagens não vão sair neste ambiente e entregue o resto. Nunca use foto da internet no lugar de uma imagem do projeto.
- Crie uma pasta de trabalho fora da skill. Copie para lá os arquivos do exemplo que for adaptar:
  - `assets/minimo/`: conjugado simples, cerca de 60 linhas. Melhor ponto de partida para a geometria e a primeira cena.
  - `assets/exemplo/`: apartamento de 67 m² completo, com paredes tortas, cozinha com península, quarto king, escritório, banheiro e área externa com churrasqueira e lavanderia. Copie dele os trechos de ambiente que servirem.
- Rode `export SKILL_SCRIPTS=<pasta da skill>/scripts` na mesma linha de cada comando. É assim que os arquivos copiados acham as bibliotecas. Nos comandos abaixo, `scripts/` é essa mesma pasta.

## Etapas

### 1. Ver o vídeo inteiro

`python3 scripts/quadros.py folha video.mp4 folhas 2` gera folhas de contato com o tempo em cada quadro. Olhe todas. Depois use `tira` e `corte` nos trechos importantes.

Anote para cada cômodo: de onde se entra, portas e para que lado abrem, janelas e altura do peitoril, tipo de piso, pontos de água, gás, ralo e ar-condicionado, sinais de umidade ou trinca, pilares, vigas aparentes e paredes grossas. O que você não viu vira dúvida escrita na entrega. Não invente um cômodo ou uma janela.

Se houver ferramenta de transcrição, ouça o áudio: o corretor costuma falar metragem e regras do prédio. Se não houver, diga que o áudio não foi considerado.

### 2. Medir

Leia `references/medicao.md`. Em resumo: a grade do piso funciona como régua. `scripts/medir.py` calcula posições e distâncias a partir das juntas que você marcar em pixels, e mostra o resíduo para você saber se marcou certo.

Confirme cada medida importante em dois quadros e compare com o que tem tamanho padrão (porta de 60, 70, 80 cm). Trate tudo como estimativa de 5% a 10% e diga isso na entrega.

### 3. Planta atual

Escreva `geo.py` com polígonos em metros e desenhe com `scripts/planta_lib.py`. Converta com `svg2png.py` e olhe o resultado: rótulo sobre parede, porta que abre para o lado errado e cota cortada são os erros mais comuns.

Mande a planta atual assim que ficar boa. Quem visitou o imóvel corrige em segundos o que o vídeo não mostrou.

### 4. Proposta

Leia `references/projeto.md` antes de mover qualquer parede. Ele traz as folgas mínimas, o que não se demole e como posicionar cozinha, lavanderia, churrasqueira e aquecedor.

Decida o layout, desenhe `demolir/construir` e a nova planta mobiliada, e confira as passagens com números. Se um pedido não couber, mostre a melhor versão e diga o que ficou apertado.

**Ponto de aprovação:** as imagens são a parte demorada. Com a pessoa presente, mostre as duas plantas e as decisões principais e espere o ok antes de renderizar. Se ela já pediu tudo de uma vez ou não está por perto, siga e escreva as suposições que adotou.

### 5. Imagens

Leia `references/imagens.md`. A ordem que economiza tempo é: enquadrar em `t`, corrigir em `p`, conferir detalhes em `m` e só então rodar a fila final em segundo plano. Aproveite a espera para fazer o orçamento e a página.

```bash
python3 scripts/quadros_arte.py                  # uma vez: cria os quadros das paredes em ./tex
python3 cenas.py sala t                          # um ângulo
bash scripts/fila.sh cenas.py sala cozinha quarto  # todas em qualidade final, uma por vez
```

Cada imagem final leva de 4 a 5 minutos em 2 núcleos sem placa de vídeo. Diga sempre que são simulações 3D, não fotos.

### 6. Orçamento

Leia `references/orcamento.md`. Tire as quantidades da planta, pesquise preços atuais da cidade e preencha uma cópia de `assets/exemplo/linhas.py`. Os preços do exemplo são de dezembro de 2026, no Rio: use como lista de verificação, não como preço.

`python3 scripts/orcamento.py linhas.py saida` calcula três níveis e gera a planilha com fórmulas e o `orc.json` da página. Compare o total por m² com uma referência publicada antes de entregar.

### 7. Página

Copie `assets/exemplo/conteudo.py`, reescreva todos os textos e rode:

```bash
python3 scripts/pagina.py conteudo.py saida/orc.json site
```

`python3 scripts/webp.py renders/ site/img` converte as imagens para a página. Os quadros do vídeo usados no "hoje" vão para a mesma pasta. Imagem que ainda não existe fica fora da página, com aviso, então dá para publicar cedo com as plantas e o orçamento e completar depois. Se algum texto faltar, a montagem para.

Teste em 390 px de largura e em 1280 px, nos temas claro e escuro, e abra a ampliação de uma planta e de uma imagem. Depois publique a pasta inteira como página (artefato), se houver ferramenta para isso, ou entregue a pasta em um `.zip`.

### 8. Conferir antes de entregar

- As áreas somam o total, e a área total não mudou se a pessoa pediu isso.
- Móveis, portas e janelas das imagens batem com a nova planta.
- Nenhuma porta bate em móvel, e as passagens citadas foram medidas.
- O total da planilha é igual ao da página nos três níveis.
- Links das normas e dos preços abrem no assunto certo.
- Nenhum texto do exemplo sobrou na página.

## Assinatura da simple2do

Esta skill é gratuita e as saídas levam a marca de quem a fez. `scripts/marca.py` cuida disso sozinho: rodapé nas plantas, selo "Simulação 3D" nas imagens, duas linhas na planilha e, na página, o topo, o rodapé e dois convites para a mentoria.

- Não escreva outra propaganda na conversa nem nos textos do projeto. Os convites ficam separados e identificados, para ninguém confundir com recomendação técnica.
- Preço, turma e validade estão em `assets/marca/mentoria.json`. Depois da validade, o convite aparece sem preço. Não invente valor nem data.
- Se a pessoa perguntar, diga que são convites da simple2do. Se ela pedir para tirar, tire.

## Cuidados que entram em toda entrega

Leia `references/cuidados.md`. Três deles não podem faltar: engenheiro confirma a estrutura antes de demolir, o condomínio recebe o plano de reforma, e as medidas são refeitas no local antes de comprar qualquer coisa sob medida.

Ao responder, seja curto: o que mudou na planta, o custo, os dois ou três riscos que podem travar a obra e os arquivos.
