"""Résolution de déplacements tactiques."""

from typing import NamedTuple, Optional

# Pas : (coût en PA, coût en énergie)
COUTS = {'O': (4, 2), 'D': (6, 3)}


class Resultat(NamedTuple):
    pa: int
    energie: int
    deplacements: int
    cause: Optional[str]  # None si la séquence est allée à son terme


def _valider(pa, energie, pas):
    for nom, valeur in (('pa', pa), ('energie', energie)):
        if isinstance(valeur, bool) or not isinstance(valeur, int) or valeur < 0:
            raise ValueError(f'{nom} doit être un entier naturel : {valeur!r}')
    if not isinstance(pas, (list, tuple)):
        raise ValueError(f'pas doit être une liste ou un tuple : {pas!r}')
    for indice, p in enumerate(pas):
        if not isinstance(p, str) or p not in COUTS:
            raise ValueError(f'pas invalide en position {indice} : {p!r}')


def resolve(pa, energie, pas):
    """Effectue les pas 'O' (orthogonal) et 'D' (diagonal) dans l'ordre.

    Toutes les entrées sont validées avant le premier déplacement : une entrée
    invalide lève ValueError, même si un pas antérieur aurait été refusé.
    Un refus faute de ressources ne lève rien : il ne consomme rien, annule
    les pas suivants et figure dans la cause du résultat.
    """
    _valider(pa, energie, pas)

    for realises, p in enumerate(pas):
        cout_pa, cout_energie = COUTS[p]
        if pa < cout_pa and energie < cout_energie:
            return Resultat(pa, energie, realises, 'PA et énergie insuffisants')
        if pa < cout_pa:
            return Resultat(pa, energie, realises, 'PA insuffisants')
        if energie < cout_energie:
            return Resultat(pa, energie, realises, 'énergie insuffisante')
        pa -= cout_pa
        energie -= cout_energie

    return Resultat(pa, energie, len(pas), None)
