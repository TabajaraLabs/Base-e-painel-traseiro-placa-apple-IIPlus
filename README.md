# Base-e-painel-traseiro-placa-apple-IIPlus
Base e painel traseiro para prender sua placa avulsa de apple II e nao ficar solto pela mesa

Base impressa em 3D, em duas metades coladas, para a placa-mae do Apple II Plus (217 x 365 mm), derivada da [base do Apple IIe](https://github.com/TabajaraLabs/Base-e-painel-traseiro-placa-apple-IIe).

![croqui](docs/croqui_base_appleIIplus_v7.png)

## Arquivos (v7)
- `stl/base_appleIIplus_traseira_v7.stl` - metade traseira, com painel traseiro (80 mm de altura, 5 mm de espessura)
- `stl/base_appleIIplus_frontal_v7.stl` - metade frontal
- `fonte/gera_base_plus_v7.py` - gerador (Python: trimesh, shapely, manifold3d); `--stl` exporta os STL
- `fonte/croqui_plus_v7.py` - gera o croqui
- `docs/` - croqui e LEIA-ME (md e pdf)

## Resumo
- Furos de 1,5 mm (parafuso de rosca soberba) em sapatas de 12 mm, nas posicoes medidas no gabarito da placa.
- Corte em Y=182; faixa de fundo fechada de 3 mm, 3 cm para cada lado; 3 encaixes em cauda de andorinha + 2 pinos laterais. Montar de cima para baixo e colar.
- Painel traseiro: 3 grupos (DB25 + 2 DE9 em pe), furo de alimentacao de 10 mm, rasgo de 40 x 20 mm.
- Cada metade cabe em mesa 300 x 300 mm e imprime sem suporte.
