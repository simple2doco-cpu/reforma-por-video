"""Exemplo mínimo: conjugado de 6,00 x 5,20 m reformado (sala + cozinha, quarto, banho)."""
import os,sys; sys.path.insert(0,os.environ.get('SKILL_SCRIPTS') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','scripts'))
from planta_lib import *
externo=B(0,0,6.0,5.2)
ambientes=dict(social=B(.15,.15,3.20,5.05),quarto=B(3.32,2.05,5.85,5.05),banho=B(3.32,.15,5.85,1.93))
vaos=dict(entrada=(B(.40,0,1.20,.15),0,2.10),quarto=(B(3.20,2.25,3.32,3.05),0,2.10),banho=(B(3.20,1.15,3.32,1.80),0,2.10),
          jsala=(B(.70,5.05,2.70,5.20),.90,2.30),jquarto=(B(3.90,5.05,5.30,5.20),1.0,2.30),jbanho=(B(5.85,.80,6.0,1.40),1.60,2.20))
