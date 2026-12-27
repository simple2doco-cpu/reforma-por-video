#!/bin/bash
# Renderiza as imagens finais uma por vez. Uso: fila.sh cenas.py cena1 cena2 ...   (rodar em segundo plano; progresso em fila.log)
c=$1; shift
for s in "$@"; do [ -f "$s.png" ] || timeout 1800 python3 "$c" "$s" f 2>&1 | grep -E "RENDER|Error|line [0-9]+" | grep -v CUEW >> fila.log; done
echo FIM >> fila.log
