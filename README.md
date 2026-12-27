# Reforma por vídeo

Uma skill gratuita da [simple2do](https://simple2do.com.br) para o Claude. Você manda o vídeo da visita a um imóvel e recebe um projeto de reforma para discutir com quem vai fazer a obra.

![Sala do exemplo, em simulação 3D](docs/exemplo-sala.webp)

*Simulação 3D do exemplo que vem na skill, um conjugado inventado de 31 m².*

## O que você recebe

- Planta atual, com medidas estimadas pelas cerâmicas do piso que aparecem no vídeo
- Desenho do que demolir e do que construir
- Nova planta mobiliada, na mesma escala
- Imagens 3D dos ambientes
- Orçamento linha por linha, em três faixas de preço, com planilha
- Uma página que junta tudo e abre no celular

![Planta do exemplo vista de cima](docs/exemplo-planta-3d.webp)

## Como instalar

### No aplicativo do Claude (sem programar)

1. Baixe o arquivo [reforma-por-video.zip](reforma-por-video.zip).
2. No computador, abra o Claude, clique em **Plugins** na barra lateral, depois em **Add** e **Upload plugin**, e envie o `.zip`. Se a sua barra mostrar **Customize**, o caminho é Customize, Skills, **+**, Upload a skill.
3. Abra uma conversa nova, anexe o vídeo e peça a reforma.

A skill precisa que a execução de código esteja ligada no seu Claude. As opções mudam conforme o plano e a versão do aplicativo.

### No Claude Code

Copie a pasta `skills/reforma-por-video` para `~/.claude/skills/`:

```bash
git clone https://github.com/simple2doco-cpu/reforma-por-video.git
mkdir -p ~/.claude/skills
cp -r reforma-por-video/skills/reforma-por-video ~/.claude/skills/
```

## Como usar

Anexe o vídeo e escreva o que você quer. Por exemplo:

> /reforma-por-video Quero integrar a sala com a cozinha e gastar até R$ 50 mil.

Diga o orçamento, a cidade, o que não pode mudar e quais móveis precisam caber. O Claude mostra as plantas primeiro e espera seu ok para gerar as imagens, que são a parte demorada: cerca de 5 minutos cada uma em um computador sem placa de vídeo.

### Como gravar um vídeo que funciona

- Ande devagar e passe por todos os cômodos, sem cortar.
- Mostre o piso até encostar nas paredes. É por ele que a skill mede.
- Filme portas, janelas, pia, ralos, aquecedor e o teto.
- Se for um imóvel de outra pessoa, peça autorização para filmar e não mostre moradores nem documentos.

## O que ela não faz

- Não substitui arquiteto nem engenheiro. Antes de abrir uma parede, um profissional precisa avaliar a estrutura no local.
- As medidas têm margem de 5% a 10%. Meça com trena antes de comprar ou contratar.
- As imagens são simulações, e o orçamento serve para planejar. O preço fechado depende de visita.
- Os preços do exemplo são de dezembro de 2026, no Rio de Janeiro. A skill pesquisa os da sua cidade a cada projeto.

## Por que aparece a marca da simple2do

A skill é gratuita. Em troca, as plantas, as imagens, a planilha e a página saem com a assinatura da simple2do, e a página traz dois convites para a nossa [mentoria](https://www.simple2do.com.br/mentoria). Eles ficam separados do projeto e não mudam nenhuma medida, preço ou recomendação.

## O que a skill baixa e para onde vão os seus dados

- O vídeo e as fotos ficam na sua conversa com o Claude. Nenhum script da skill envia esses arquivos, nem qualquer outro dado, para a simple2do ou para outro serviço.
- O `instalar.sh` baixa bibliotecas públicas do Python (PyPI), incluindo o Blender (`bpy`), e o navegador Chromium pelo Playwright.
- Para o orçamento, o Claude pesquisa preços na internet. Não coloque endereço nem nome de morador no pedido.
- A página gerada carrega as letras do Google Fonts quando é aberta, e os links da simple2do só abrem se você clicar.

## O que tem na pasta

| Caminho | Conteúdo |
| --- | --- |
| `SKILL.md` | O passo a passo que o Claude segue |
| `references/` | Regras de medição, projeto, imagens, orçamento e cuidados |
| `scripts/` | Desenho da planta, 3D, contas e montagem da página |
| `assets/marca/` | Logotipo, selo e dados do convite |
| `assets/minimo/` | Conjugado simples, para começar |
| `assets/exemplo/` | Apartamento completo, para copiar trechos |

O script `instalar.sh` baixa as bibliotecas, incluindo o Blender em versão Python (`bpy`), que tem licença própria.

## Licença

MIT. Pode usar, mudar e compartilhar, mantendo o aviso de autoria. Achou um erro? Abra uma issue.
