import csv

valides = 0
invalides = 0
total_ventes = 0

with open("commandes.csv", encoding="utf-8") as fichier:
    lecteur = csv.DictReader(fichier)

    for numero_ligne, ligne in enumerate(lecteur, start=2):

        try:
            # Vérifier que l'id client est présent
            id_client = ligne["id_client"].strip()

            if id_client == "":
                print(f"Ligne {numero_ligne} : id_client manquant")
                invalides += 1
                continue

            # Vérifier que le montant est présent
            montant_texte = ligne["montant"].strip()

            if montant_texte == "":
                print(f"Ligne {numero_ligne} : montant vide")
                invalides += 1
                continue

            # Conversion en nombre
            montant = float(montant_texte)

            # Vérifier montant négatif
            if montant < 0:
                print(f"Ligne {numero_ligne} : montant négatif ({montant})")
                invalides += 1
                continue

            # Commande valide
            valides += 1
            total_ventes += montant

        except ValueError:
            print(
                f"Ligne {numero_ligne} : montant invalide ({ligne['montant']})"
            )
            invalides += 1

print("\n----- RÉSUMÉ -----")
print("Commandes valides   :", valides)
print("Commandes invalides :", invalides)
print("Total des ventes    :", total_ventes, "€")

