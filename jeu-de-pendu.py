import random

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

game = {"secret_word": secret_word, "guess_world": "_ " * len(secret_word), "life": 9}

# print(words_list)
# print(secret)
print(f" Lettre : {game['guess_world']} | vie : {game['life']} ")

while True:

    lettre = input("Tapez une seule lettre : >> ")

    if lettre in game["secret_word"] and lettre not in game["guess_world"]:
        guess_world_list = list(game["guess_world"])
        for index, l in enumerate(game["secret_word"]):
            if l == lettre:
                guess_world_list[index] = lettre
        game["guess_world"] = "".join(guess_world_list)

    elif lettre not in game["secret_word"]:
        game["life"] -= 1
    print(f" Lettre : {game['guess_world']} | vie : {game['life']} ")

    if "_" not in game["guess_world"]:
        print("gagné !")
        break
    elif game["life"] < 1:
        print("perdu !" + " ==> la mot est : " + game["secret_word"])
        break
