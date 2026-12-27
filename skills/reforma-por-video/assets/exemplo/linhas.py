"""Linhas do orçamento do exemplo (preços de dezembro de 2026). Serve de lista de verificação: troque quantidades, preços e fontes a cada projeto."""
NOME='Orcamento da reforma'
F=1.05   # mão de obra: tabela de São Paulo -> Rio de Janeiro
f=lambda a,b,c:(round(a*F,2),round(b*F,2),round(c*F,2)); z=(0,0,0)
ADM=(.10,.15,.20); RES=(.15,.15,.15); SEM_ADM=("Projeto e responsabilidade técnica",)
G=[
("Projeto e responsabilidade técnica",[
 ("Projeto de arquitetura e interiores","planta, detalhamento e plano de reforma",67.5,"m²",(90,160,220),z,z,"P"),
 ("Avaliação estrutural com ART","engenheiro confere viga, pilares e prumada antes de abrir",1,"vb",(1500,2500,4500),z,z,"E"),
 ("Taxas de RRT e ART","",2,"un",(130.64,130.64,130.64),z,z,"P")]),
("Demolição e preparação",[
 ("Proteção, mobilização e limpeza final","",1,"vb",(1200,1900,2800),(400,700,1100),z,"E"),
 ("Demolir paredes da cozinha","com escoramento",9.5,"m²",f(84,190,300),(35,65,110),z,"E"),
 ("Retirar pisos antigos","dentro e fora",69,"m²",f(31,45,60),(2,4,6),z,"P"),
 ("Retirar azulejos da cozinha e do banheiro","",26,"m²",f(31,45,60),(2,4,6),z,"P"),
 ("Retirar armário com tanque, louças, portas, janelas e toldo","",1,"vb",(900,1400,2200),z,z,"E"),
 ("Caçambas e descida do entulho","",3,"un",(250,400,650),(450,650,850),z,"E")]),
("Paredes e contrapiso",[
 ("Fechar parte do vão duplo e a janela interna","",1.8,"m²",f(250,370,520),(120,180,260),z,"E"),
 ("Reforço das duas aberturas","viga metálica ou verga, se o cálculo pedir",1,"vb",(900,2400,5000),(900,2600,7000),z,"E"),
 ("Reboco e acertos de parede","",40,"m²",f(35,59,75),(12,16,22),z,"P"),
 ("Contrapiso novo","",66,"m²",f(35,46,60),(14,20,27),z,"P")]),
("Impermeabilização",[
 ("Área externa e corredor","manta, proteção mecânica e teste",22.5,"m²",f(55,84,125),(50,76,120),z,"P"),
 ("Box, cozinha e lavanderia","membrana",10,"m²",f(30,43,60),(35,50,80),z,"E"),
 ("Tratar mofo e trinca das paredes externas","",36,"m²",f(22,33,48),(18,28,42),z,"E")]),
("Elétrica e iluminação",[
 ("Refazer fiação e pontos","circuitos próprios para forno, ar e máquinas",67.5,"m²",f(89,105,140),(50,68,95),z,"P"),
 ("Quadro novo com DR e DPS","",1,"un",f(645,860,1080),(700,790,950),z,"P"),
 ("Luminárias, fitas de LED e pendentes","24 spots, 12 m de LED, 4 pendentes",1,"vb",(900,1300,1900),(2300,4300,8000),z,"E")]),
("Hidráulica e gás",[
 ("Pontos de água e esgoto","cozinha, banheiro, gourmet e lavanderia",14,"un",f(130,180,260),(80,120,170),z,"E"),
 ("Aquecedor a gás fora do banheiro","aparelho, exaustão, ponto e teste",1,"vb",(900,1500,2300),(600,900,1400),(1700,2700,4200),"E"),
 ("Louças, cubas e metais","vaso, 4 cubas, 4 torneiras, ducha",1,"vb",(700,950,1400),(3000,5400,10500),z,"E"),
 ("Box de vidro, espelho e acessórios","",1,"vb",(180,250,400),(1100,1750,3000),z,"E")]),
("Pisos e revestimentos",[
 ("Porcelanato amadeirado 20 x 120","49 m² de piso, compra de 55 m²",49,"m²",f(58,110,160),(121,161,222),z,"P"),
 ("Piso antiderrapante externo","",17,"m²",f(58,78,98),(90,128,190),z,"P"),
 ("Banheiro: paredes e piso","",17,"m²",f(65,92,125),(95,154,260),z,"P"),
 ("Frontão da cozinha e da lavanderia","",4.4,"m²",f(95,135,190),(130,242,420),z,"E"),
 ("Tijolinho na parede da churrasqueira","",8.5,"m²",f(75,105,150),(110,170,260),z,"E"),
 ("Rodapé","",40,"m",f(11,15,22),(18,31,48),z,"E")]),
("Forro e pintura",[
 ("Forro de gesso da área social","com cortineiro",28,"m²",f(50,61,85),(45,58,80),z,"P"),
 ("Massa e pintura interna","129 m² de parede e 55 m² de teto",184,"m²",f(30,40,58),(10,14,20),z,"P"),
 ("Pintura externa","",38,"m²",f(29,40,50),(11,16,24),z,"P")]),
("Portas e janelas",[
 ("Janelas de alumínio preto","sala, quarto e escritório",3,"un",(250,370,550),(1100,2750,4250),z,"P"),
 ("Portas de vidro da varanda e de serviço","",2,"un",(180,250,400),(1500,2600,4200),z,"E"),
 ("Janelas pequenas","cozinha e banheiro",3,"un",(70,100,150),(250,500,900),z,"E"),
 ("Portas de madeira","entrada, escritório, banheiro e a de correr do quarto",4,"un",(180,250,380),(650,1300,2400),z,"E")]),
("Cobertura da área externa",[
 ("Estrutura metálica e telha isolante","",10.1,"m²",(110,230,320),(170,400,530),z,"P"),
 ("Faixa de vidro laminado","",3.9,"m²",(250,350,500),(950,1350,1900),z,"P"),
 ("Forro ripado","",10.1,"m²",(70,110,160),(160,310,560),z,"E"),
 ("Brise e painel vazado","",6,"m²",(110,160,240),(350,620,1050),z,"E"),
 ("Calha, rufos e ralo","",1,"vb",(300,450,700),(550,900,1500),z,"E")]),
("Churrasqueira a carvão",[
 ("Churrasqueira com tijolo refratário","",1,"un",(900,1500,2300),(1600,3200,5000),z,"P"),
 ("Coifa e duto acima do telhado","",1,"un",(300,500,900),(1000,1900,3600),z,"E")]),
("Bancadas de quartzo",[
 ("Cozinha, gourmet, lavanderia e banheiro","",6.7,"m²",(180,220,300),(1020,1580,2200),z,"P")]),
("Ar-condicionado",[
 ("Três splits inverter instalados","sala, quarto e escritório",3,"un",(650,950,1300),(350,550,800),(1750,2570,3900),"P")]),
("Marcenaria sob medida",[
 ("Cozinha e península","",1,"vb",z,z,(15000,21000,30000),"P"),
 ("Painel de TV e rack","",1,"vb",z,z,(3000,6500,8000),"P"),
 ("Aparador do jantar","",1,"vb",z,z,(1900,3200,5200),"E"),
 ("Guarda-roupa de 2,80 m","",1,"vb",z,z,(8000,11500,14000),"P"),
 ("Cabeceira ripada e criados","",1,"vb",z,z,(2800,5200,9000),"E"),
 ("Mesa e estante do escritório","",1,"vb",z,z,(5500,9800,16000),"P"),
 ("Gabinetes do gourmet e da lavanderia","com prateleiras",1,"vb",z,z,(4200,7800,12500),"E"),
 ("Gabinete do banheiro","",1,"vb",z,z,(1060,1300,2200),"P")]),
("Móveis e decoração",[
 ("Sala","sofá de 2,10 m, poltrona, mesas de centro e tapete",1,"vb",z,z,(3800,6600,13000),"E"),
 ("Jantar","mesa e 6 cadeiras",1,"vb",z,z,(2320,5280,9800),"P"),
 ("Quarto","cama box king, roupa de cama e tapete",1,"vb",z,z,(2700,6000,11500),"P"),
 ("Escritório","cadeira ergonômica, sofá-cama e tapete",1,"vb",z,z,(2500,4050,7500),"E"),
 ("Área externa","mesa, 3 cadeiras, banco estofado e varal",1,"vb",(120,150,180),z,(2600,4900,8800),"E"),
 ("Cortinas e persianas","",1,"vb",(180,350,500),z,(1900,3900,7500),"E"),
 ("Plantas, quadros e objetos","",1,"vb",z,z,(1500,3500,7000),"E")]),
("Eletrodomésticos",[
 ("Cozinha","geladeira, cooktop, forno e coifa",1,"vb",z,z,(6200,9700,15500),"E"),
 ("Área externa","lava-louças, lavadora e frigobar",1,"vb",z,z,(5300,8000,13000),"E"),
 ("TVs","sala e quarto",1,"vb",z,z,(3200,4300,7500),"E")]),
]
FONTES=[
("Mão de obra por serviço (tabela SP, out/2026)","Lar Pontual Engenharia","https://larpontual.com.br/portal/custo-de-reforma-por-m2"),
("Ajuste de São Paulo para o Rio (SINAPI, nov/2026)","IBGE","https://ftp.ibge.gov.br/Precos_Custos_e_Indices_da_Construcao_Civil/Fasciculo_Indicadores_IBGE/sinapi_202611caderno.pdf"),
("Projeto de arquitetura por m²","Lar Pontual Engenharia","https://larpontual.com.br/portal/quanto-custa-projeto-de-arquitetura"),
("Taxa de RRT em 2026","Cronoshare","https://www.cronoshare.com.br/quanto-custa/contratar-arquiteto/sao-paulo"),
("Elétrica completa em apartamento de 70 m²","Monitor do Mercado","https://monitordomercado.com.br/economia-2/422176-quanto-custa-refazer-a-eletrica-de-um-apartamento-de-70-m²-em-2026-abrir-e-fechar-as-paredes-pesa-no-orcamento/"),
("Fiação por m² e quadro de disjuntores","Lar Pontual Engenharia","https://larpontual.com.br/portal/quanto-cobra-um-eletricista"),
("Manta asfáltica","Lar Pontual Engenharia","https://larpontual.com.br/portal/ferramentas/base-larpontual/manta-asfaltica"),
("Impermeabilização com proteção mecânica","Monitor do Mercado","https://monitordomercado.com.br/economia-2/403280-quanto-custa-impermeabilizar-uma-laje-em-julho-de-2026-com-manta-asfaltica-primer-regularizacao-e-acabamento/"),
("Porcelanato amadeirado 20 x 120","Telhanorte","https://www.telhanorte.com.br/porcelanato-20x120"),
("Janelas de alumínio","Monitor do Mercado","https://monitordomercado.com.br/economia-2/399758-quanto-custa-trocar-janelas-de-ferro-por-aluminio-em-2026-e-o-detalhe-da-fachada-que-pode-travar-a-reforma-no-condominio/"),
("Telha isolante com estrutura","Monitor do Mercado","https://monitordomercado.com.br/economia-2/400538-quanto-custa-trocar-o-telhado-antigo-por-telha-sanduiche-em-2026-e-o-detalhe-que-muda-calor-barulho-de-chuva-e-preco-final-da-obra/"),
("Cobertura de vidro","Monitor do Mercado","https://monitordomercado.com.br/noticias/402451-quanto-custa-fazer-uma-garagem-coberta-em-julho-de-2026-com-estrutura-metalica-telha-termoacustica-ou-policarbonato/"),
("Churrasqueira de tijolinho","Olhar Digital","https://olhardigital.com.br/curiosidades/?p=5830"),
("Bancada de quartzo instalada","BMC News","https://bmcnews.com.br/?p=386455"),
("Instalação de split","Monitor do Mercado","https://monitordomercado.com.br/economia-2/404894-quanto-custa-instalar-um-ar-condicionado-split-em-2026-o-aparelho-barato-pode-dobrar-de-preco-quando-entram-tubulacao-eletrica-e-mao-de-obra/"),
("Aparelhos split inverter","Magalu","https://magazineluiza.com.br/busca/arcondicionado+12+000+btus"),
("Marcenaria por ambiente","Monitor do Mercado","https://monitordomercado.com.br/noticias/392782-quanto-custa-instalar-moveis-planejados-em-um-apartamento-de-70-metros-quadrados-em-maio-de-2026/"),
("Marcenaria por m²","Monitor do Mercado","https://monitordomercado.com.br/economia-2/400537-quanto-custa-fazer-moveis-planejados-em-2026-e-por-que-cozinha-closet-e-lavanderia-podem-custar-mais-que-a-reforma-civil-inteira/"),
("Gabinete de banheiro","Lar Pontual Engenharia","https://larpontual.com.br/portal/preco-de-marceneiro"),
("Cama box king","Magalu","https://m.magazineluiza.com.br/busca/cama+box+king/"),
("Mesa de jantar com 6 cadeiras","Magalu","https://www.magazineluiza.com.br/busca/mesa+440"),
("Sofá de 2,20 m","Mercado Livre","https://www.mercadolivre.com.br/loja/lyam-decor"),
]
NOTAS=["Preços consultados em 23/12/2026. Mão de obra de São Paulo ajustada em 5% para o Rio.","As linhas marcadas como estimativa não têm fonte publicada: são valores de referência para pedir orçamento.","Quantidades tiradas da planta estimada pelo vídeo. Refaça com as medidas do local antes de contratar."]
