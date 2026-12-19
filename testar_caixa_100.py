"""Prova 100/100 do caixa: meta R$ 3.000, reinvestimento, Mosca."""
from caixa import Caixa

ok = 0
for i in range(100):
    c = Caixa()
    c.marcar_pix_cadastrado()
    # lucro em duas vendas que somam a meta exata
    metade = 1500.00
    s1 = c.registrar_lucro(metade)
    antes = (s1["meta_atingida"] is False and s1["falta_para_meta"] == 1500.00
              and s1["saldo"] == 1500.00 and s1["pix_cadastrado"] is True)
    s2 = c.registrar_lucro(metade)
    meta = (s2["meta_atingida"] is True and s2["falta_para_meta"] == 0.0
            and s2["avisar_dono_transferir"] is True and s2["lucro_total"] == 3000.00)
    s3 = c.reinvestir(500.00, "lingerie de renda")
    reinv = (s3["reinvestido"] == 500.00 and s3["saldo"] == 2500.00)
    # bloqueios: sem saldo e valor inválido
    bloqueios = 0
    for fn in (lambda: c.reinvestir(99999.00), lambda: c.entrada(0),
               lambda: c.registrar_lucro(-1)):
        try:
            fn()
        except ValueError:
            bloqueios += 1
    ok += antes and meta and reinv and bloqueios == 3 and c.mosca is not None

print(f"{ok}/100")
assert ok == 100
