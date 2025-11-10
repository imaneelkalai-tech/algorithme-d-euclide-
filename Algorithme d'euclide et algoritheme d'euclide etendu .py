
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pgcd_euclid_diophantienne.py
Calcul du PGCD (GCD) de deux entiers par l'algorithme d'Euclide.
Affiche toutes les étapes de la division : a = b*q + r
et résout l'équation diophantienne ax + by = c
avec solution particulière et générale.
"""

def lire_entier(prompt):
    """Lire un entier depuis l'entrée utilisateur avec validation."""
    while True:
        try:
            s = input(prompt)
            if s.strip().lower() in ('q', 'quit', 'exit'):
                print("Sortie demandée. Au revoir.")
                raise SystemExit
            return int(s)
        except ValueError:
            print("Entrée invalide — veuillez saisir un entier (ou 'q' pour quitter).")

# Algorithme d'Euclide avec étapes
def euclide_avec_etapes(a, b):
    etapes = []
    while b != 0:
        q = a // b
        r = a % b
        etapes.append((a, b, q, r))
        a, b = b, r
    return abs(a), etapes

def afficher_etapes(etapes):
    if not etapes:
        print("Aucune division effectuée.")
        return
    print("\nÉtapes de la division (a = b*q + r) :")
    print("-" * 48)
    print(f"{'n°':>2} | {'a':>10} | {'b':>10} | {'q':>6} | {'r':>8}")
    print("-" * 48)
    for i, (a, b, q, r) in enumerate(etapes, start=1):
        print(f"{i:2d} | {a:10d} | {b:10d} | {q:6d} | {r:8d}")
    print("-" * 48)

# Algorithme d'Euclide étendu
def euclide_etendu(a, b):
    """
    Retourne (g, x, y) tel que a*x + b*y = g = PGCD(a,b)
    """
    if b == 0:
        return a, 1, 0
    g, x1, y1 = euclide_etendu(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y

# Résolution de l'équation diophantienne
def resoudre_diophantienne(a, b, c):
    g, x, y = euclide_etendu(a, b)
    if c % g != 0:
        print(f"\n❌ L'équation {a}x + {b}y = {c} n'a pas de solution entière car {g} ne divise pas {c}.")
        return
    facteur = c // g
    x0 = x * facteur
    y0 = y * facteur

    print(f"\n✅ L'équation {a}x + {b}y = {c} admet des solutions :")
    print(f"→ PGCD({a}, {b}) = {g}")
    print(f"→ Solution particulière : x₀ = {x0}, y₀ = {y0}")
    print("\n🧮 Solution générale :")
    print(f"x = {x0} + ({b}//{g}) * t")
    print(f"y = {y0} - ({a}//{g}) * t   (t ∈ ℤ)")

def main():
    print("=== Calcul du PGCD & Équation Diophantienne ===")
    try:
        a = lire_entier("Entier a : ")
        b = lire_entier("Entier b : ")
        c = lire_entier("Entier c (pour ax + by = c) : ")
    except SystemExit:
        return

    if a == 0 and b == 0:
        print("PGCD(0,0) n'est pas défini et l'équation n'a pas de solution.")
        return

    # Calcul du PGCD avec étapes
    pgcd_val, etapes = euclide_avec_etapes(abs(a), abs(b))
    afficher_etapes(etapes)
    print(f"\n🔹 PGCD({a}, {b}) = {pgcd_val}")

    # Résolution de l'équation diophantienne
    resoudre_diophantienne(a, b, c)

    print("\nRemarques :")
    print("- Le calcul s'est fait sur les valeurs absolues des entiers fournis.")
    print("- t est un entier (t ∈ ℤ) qui permet de générer toutes les solutions.")

if __name__ == "__main__":
    main()
