from article import Article

a1 = Article("A001", "Stylo bleu", 1.2, 100)
a2 = Article("A002", "Cahier 96 pages", 2.5, 50)
a3 = Article("A003", "Règle 30cm", 0.8, 80)

articles = [a1, a2, a3]

for a in articles:
    print(a)

total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")
