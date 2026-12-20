#!/bin/sh
# refaz tudo a partir do gerador + chaves desenhadas à mão (rodar de sprites/madrugada/galope/src)
set -e
python3 dumpbody.py frames_b 0,1,3,4,5 ../keys/b_f
python3 key_f2.py > /dev/null && cp ../keys/b_recolhida.txt ../keys/b_f2.txt
python3 polish_b.py
python3 make_a.py
python3 export.py b galope_amplo_m20 "amplo: tronco 21 a 25 col." --overwrite
python3 export.py a galope_suave_m20 "suave: tronco 22 a 24 col." --overwrite
