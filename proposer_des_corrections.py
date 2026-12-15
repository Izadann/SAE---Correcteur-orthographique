#
#
# Proposer une correction
#
#

import difflib

def TrouverUneCorrection(mot, dictionnaire):
    corrections = difflib.get_close_matches(mot,dictionnaire,n=3,cutoff=0.6) #fonction qui propose des corecions a partire de la liste
    return corrections

def ProposerUneCorrection(texte, dictionnaire):
    mots = texte.split() #on separe les mot pour les utiliser un par un psk la fonction marche comme ca

    for mot in mots:
        mot_propre = mot.lower().strip(".,!?;:") #on enleve les caractere et tout psk le dictionnaire n'a pas tout ca

        if mot_propre not in dictionnaire: #si le mot n'est pas dans le dictionnaire --> on proposer une correction (avec ProposerUneCorrection lol)

            corrections = TrouverUneCorrection(mot_propre, dictionnaire)

            if corrections: #on affiche les resusltats des corrections
                print(f"Erreur : {mot}")
                print(f"Corrections possibles : {corrections}")
                print("----------------------")