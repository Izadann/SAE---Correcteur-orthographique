#
#
# Ouvrir le texte à vérifier
#
#

def ouverture_texte_fcnt(fichier: str) -> str | int:
    '''
    Renvoie le texte contenu dans le fichier sous format str ou -1 si le fichier n'existe pas.

    Parameters
    ----------
    fichier : str
        Le chemin vers le fichier texte.
    
    returns
    -------
    str | int
        Le texte contenu dans le fichier ou -1 si le fichier n'existe pas.
    
    '''
    try:
        file = open(fichier, 'r', encoding='utf8') # Ouverture du fichier
        texte = file.read()                        # Lecture du fichier
    except FileNotFoundError:
        return -1
    
    return texte

def decouper_texte(texte: str, suppr_espaces_consecutifs=False, suppr_retours=True) -> list[str]:

    '''
    Coupe le texte aux espaces et le met sous forme de liste.
    
    Parameters
    ----------
    texte : str
        Le texte à découper.
    
    returns
    -------
    liste
        La liste des mots séparés par les espaces.
    
    '''
    if texte==-1:
        return -1
    decoupage = texte.split(' ') # séparation des mots séparés par des espaces
    if suppr_espaces_consecutifs:
        while '' in decoupage:
            decoupage.remove('')

    


    return decoupage