import random

in_game = True

while in_game:

    print("----" * 5 + "jeu de pendu" + "----" * 5)

    words = """
    renverser
    chirurgien
    laid
    lapin
    cloquer
    tourbillon
    marathon
    chercheur
    mineur
    monde
    """
    words_list = words.split()
    secret = random.randint(0, len(words_list) - 1)
    secret_word = words_list[secret]

    game = {
        "secret_word": secret_word,
        # 1 - Ajouter un espace après les tirets / lettres devinées pour une meilleure lisibilité : "_ "
        "guess_word": "_ " * len(secret_word),
        "life": 9,
        # 3 - Afficher au joueur les lettres qu'il a essayées.
        "guessed_word": set(),
    }

    # print(words_list)
    # print(secret)

    # 4 - Améliorer l'affichage du jeu en utilisant des chaînes multi-lignes formatées.

    print(
        f"""
        ------------------------------------
        ------------------------------------
        NOUVELLE PARTIE PENDU

        Lettres : {game['guess_word']} | vie : {game['life']}
        ------------------------------------
        ------------------------------------

    """
    )

    while True:

        lettre = input("Tapez une seule lettre : >> ")
        # 2 - Vérifier que le joueur entre bien une seule lettre.
        if lettre.isalpha() and len(lettre) == 1:
            game["guessed_word"].add(
                lettre
            )  # 3 - Pour afficher au joueur les lettres qu'il a essayées.

            if lettre in game["secret_word"] and lettre not in game["guess_word"]:
                guess_word_list = list(game["guess_word"])
                for index, l in enumerate(game["secret_word"]):
                    if l == lettre:
                        guess_word_list[index * 2] = lettre
                game["guess_word"] = "".join(guess_word_list)

            elif lettre not in game["secret_word"]:
                game["life"] -= 1

            print(
                f"""
                ------------------------------------
                Lettre : {game['guess_word']} | vie : {game['life']} | lettre essayés : {game['guessed_word']}
                ------------------------------------
                """
            )

            if "_" not in game["guess_word"]:
                print("gagné !")
                # 5 - À la fin d'une partie demander au joueur s'il veut rejouer. Si oui, recommencer une partie.
                replay = input("Rejouer ? (y/Y/o/O): ")
                if replay not in ["y", "Y", "o", "O"]:
                    in_game = False
                break
            elif game["life"] < 1:
                print("perdu !" + " ==> la mot est : " + game["secret_word"])
                # 5 - À la fin d'une partie demander au joueur s'il veut rejouer. Si oui, recommencer une partie.
                replay = input("Rejouer ? (y/Y/o/O): ")
                if replay not in ["y", "Y", "o", "O"]:
                    in_game = False
                break
