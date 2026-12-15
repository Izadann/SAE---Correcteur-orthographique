#
#
# Charger un dictionnaire
#
#

def charger_un_dictionnaire_fcnt(fichier):
        '''
        Renvoie le dictionnaire souhaité sous forme de liste de mots
    
        Parameters
        ----------
        fichier : str
            Le chemin vers le dictionnaire --> fichier texte.

        returns
        -------
        str | int
            Le texte contenu dans le fichier sous forme de liste ou -1 si le fichier n'existe pas.
        '''
        try:
            with open(fichier, "r", encoding="utf-8") as dictionnaire:
                liste_dico_contenu = dictionnaire.read().split()

        except FileNotFoundError:
            return -1

        liste_dico_contenu = list(dict.fromkeys(mot.strip().lower() for mot in liste_dico_contenu if mot.strip()))

        return liste_dico_contenu