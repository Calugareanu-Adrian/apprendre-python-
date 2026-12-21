# Calculatrice Python

Bonjour ! 👋

Voici mon tout premier projet publié sur GitHub : une calculatrice en Python qui fonctionne dans le terminal.

## Ce que fait mon programme

1. Il demande un premier nombre (`x`).
2. Il demande un deuxième nombre (`y`).
3. Il demande quelle opération faire : addition, soustraction, division ou multiplication.
4. Il affiche le résultat.

## Comment il est fait

J'ai écrit une fonction par opération :

- `addition(x, y)`
- `soustraction(x, y)`
- `multiplication(x, y)`
- `division(x, y)`

Pour la division, j'ai ajouté une vérification : si `y` vaut 0, le programme affiche « impossible » au lieu de planter.

Le programme utilise :

- `input()` et `int()` pour lire les nombres tapés au clavier ;
- `if` / `elif` pour appeler la bonne fonction selon l'opération choisie ;
- `print()` pour afficher le résultat.

Entrer deux nombres entiers, puis écrire le nom de l'opération en minuscules (par exemple `addition`).

## Exemple

```
donne un nombre
x = 8
Vous avez saisi : 8
donne un autre nombre
y = 2
le nombre est 2
choisi ton operation , addition , soustraction , division , multiplication?
z = division
ton resultat est 4.0
```

## À propos

Je débute en Python, tous les conseils sont les bienvenus ! 🙂

Jeu du nombre mystère – Python
Description

Pour apprendre les bases de Python, j'ai créé un petit jeu du nombre mystère.

Le principe est simple : l'ordinateur génère un nombre aléatoire entre 1 et 100, et le joueur doit essayer de le deviner.
Fonctionnalités

    Génération d'un nombre aléatoire avec random.randint().
    Saisie d'un nombre avec input().
    Indications pour savoir si le nombre recherché est plus grand ou plus petit.
    Maximum de 10 tentatives.
    Compteur de tentatives.
    Message de victoire ou de défaite.

Ce que j'ai appris

Avec ce projet, j'ai découvert et pratiqué :

    Les variables.
    Les conditions (if, elif, else).
    Les boucles (while).
    L'instruction break.
    Les conversions avec int().
    Le module random.
    L'affichage avec print().

Objectif

Ce projet est une première étape dans mon apprentissage de Python. Mon objectif est de progresser en programmation en créant des petits projets de plus en plus complexes.

Projet réalisé dans le cadre de mon apprentissage personnel de Python.
        
     
          


