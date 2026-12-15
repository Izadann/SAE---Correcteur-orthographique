import difflib
import proposer_des_corrections
import reperer_des_mots_inconnus
import ouverture_texte
import charger_un_dictionnaire

dictionnaire_utilisateur="francais.txt"
fichier_a_verfier="test.txt"

#
#
# Fonction principale
#
#

def application(dictionnaire: str, fichier_a_verifier: str):

    liste_dico_contenu = charger_un_dictionnaire.charger_un_dictionnaire_fcnt(dictionnaire)

    if liste_dico_contenu == -1:
        print("Dictionnaire introuvable")
        return

    texte = ouverture_texte.ouverture_texte_fcnt(fichier_a_verifier)

    if texte == -1:
        print("Fichier introuvable")
        return

    mots = texte.split()

    for mot in mots:

        mot_propre = mot.lower()

        if not reperer_des_mots_inconnus.correct(mot_propre, liste_dico_contenu):

            print("Mot inconnu :", mot)

            mot_recherche = mot_propre.strip('.,!?;:"')

            corrections = proposer_des_corrections.TrouverUneCorrection(mot_recherche, liste_dico_contenu)

            if corrections:
                print("Corrections possibles :", corrections)

            print("----------------------")

application(dictionnaire_utilisateur, fichier_a_verfier)
