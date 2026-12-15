#
#
# Repérer les mots inconnus
#
#

def correct(mot: str, dictionnaire: list) -> bool:

    if mot in dictionnaire or mot == '\n':
        return True

    if mot[-1] in ['.', ',', ';', ':', '!', '?']:
        return correct(mot[:-1], dictionnaire)

    if mot.startswith('"') and mot.endswith('"'):
        return correct(mot[1:-1], dictionnaire)

    if mot.startswith('"'):
        return correct(mot[1:], dictionnaire)

    if mot.endswith('"'):
        return correct(mot[:-1], dictionnaire)

    return False


def correct_ponctuation(mot: str, ponct: str, dictionnaire: list) -> bool:

    if mot.count(ponct) != 1:
        return False

    if mot[-1] != ponct:
        return False

    return correct(mot[:-1], dictionnaire)

def correct_guillemet(mot, dictionnaire):

    '''
        Vérifie si le mot est correct s'il contient un ou des guillemets.
    
        Parameters
        ----------
        mot : str
            Le mot à vérifier.
        dictionnaire : list
            Le dictionnaire utilisé pour corriger les mots.
        
        Returns
        -------
        bool
            True si le mot est correct, False sinon.
        '''
    
    for i in range(len(mot)):
        lettre = mot[i]
        if lettre == '"' and not (i == 0 or i == len(mot)-1):
            return False
    ind = list(mot).index('"')

    if ind == 0:
        return correct(mot[1:], dictionnaire)
    else:
        return correct(mot[:-1], dictionnaire)