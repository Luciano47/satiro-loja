from mosca_seguranca import MoscaSeguranca
class Loja:
 def __init__(self): self.mosca=MoscaSeguranca(); self.produtos=[]; self.pedidos=[]
 def cadastrar(self,nome,custo,margem,fornecedor):
  p={"nome":nome,"preco":round(custo*(1+margem),2),"fornecedor":fornecedor}; self.produtos.append(p); return p
 def pedido(self,produto,cliente):
  self.mosca.vigiar("loja","pedido"); ped={"produto":produto,"cliente":cliente,"status":"aguardando fornecedor"}; self.pedidos.append(ped); return ped
if __name__=="__main__":
 l=Loja(); print(l.cadastrar("Exemplo",50,0.5,"Fornecedor")); print(l.pedido("Exemplo","Cliente"))
