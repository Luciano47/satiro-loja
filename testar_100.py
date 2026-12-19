from loja import Loja
ok=0
for i in range(100):
 l=Loja(); p=l.cadastrar(f"P{i}",100,0.5,"F"); ok+=p["preco"]==150 and l.pedido(f"P{i}","C")["status"]=="aguardando fornecedor"
print(f"{ok}/100")
