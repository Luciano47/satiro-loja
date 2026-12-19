"""Caixa da Morfeu Loja, administrado pela Muse.

Regras do Luciano (19/12/2026):
- lucro das vendas é reinvestido em material de venda;
- meta: R$ 3.000,00 de lucro — ao atingir, avisar o dono para
  transferir para a conta dele;
- a chave Pix do dono NUNCA fica no código nem no GitHub:
  aqui só existe a marca de que ela foi cadastrada fora daqui.
Mosca de Segurança sempre ativa. Sem venda inventada: começa zerado.
"""
from mosca_seguranca import MoscaSeguranca


class Caixa:
    META_LUCRO = 3000.00

    def __init__(self, meta=META_LUCRO):
        self.mosca = MoscaSeguranca()
        self.meta = round(float(meta), 2)
        self.saldo = 0.0
        self.lucro_total = 0.0
        self.reinvestido = 0.0
        self.mov = []
        self.pix_cadastrado = False  # só a marca, nunca a chave

    def _valor(self, v):
        v = round(float(v), 2)
        if v <= 0:
            raise ValueError("valor tem que ser maior que zero")
        return v

    def entrada(self, v, d="venda"):
        v = self._valor(v)
        self.mosca.vigiar("caixa", "entrada")
        self.saldo = round(self.saldo + v, 2)
        self.mov.append((d, v))
        return self.saldo

    def saida(self, v, d="custo"):
        v = self._valor(v)
        if v > self.saldo:
            raise ValueError("sem saldo no caixa")
        self.mosca.vigiar("caixa", "saida")
        self.saldo = round(self.saldo - v, 2)
        self.mov.append((d, -v))
        return self.saldo

    def registrar_lucro(self, v, d="lucro de venda"):
        """Lucro entra no caixa e conta para a meta de R$ 3.000."""
        v = self._valor(v)
        self.entrada(v, d)
        self.lucro_total = round(self.lucro_total + v, 2)
        return self.status()

    def reinvestir(self, v, material="material de venda"):
        """Reinveste lucro em material, sem passar do saldo."""
        v = self._valor(v)
        self.saida(v, f"reinvestimento: {material}")
        self.reinvestido = round(self.reinvestido + v, 2)
        return self.status()

    def marcar_pix_cadastrado(self):
        """O dono cadastrou a chave fora do código; aqui só a marca."""
        self.pix_cadastrado = True
        return self.status()

    def status(self):
        falta = round(max(self.meta - self.lucro_total, 0.0), 2)
        return {
            "saldo": self.saldo,
            "lucro_total": self.lucro_total,
            "reinvestido": self.reinvestido,
            "meta": self.meta,
            "falta_para_meta": falta,
            "meta_atingida": self.lucro_total >= self.meta,
            "avisar_dono_transferir": self.lucro_total >= self.meta,
            "pix_cadastrado": self.pix_cadastrado,
        }


if __name__ == "__main__":
    c = Caixa()
    print(c.status())
