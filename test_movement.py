import unittest

from movement import Resultat, resolve


class TestResolve(unittest.TestCase):
    def test_sequence_realisable(self):
        pas = ['O'] * 6 + ['D'] * 4
        self.assertEqual(resolve(60, 40, pas), Resultat(12, 16, 10, None))

    def test_tuple_accepte(self):
        self.assertEqual(resolve(10, 10, ('O', 'D')), Resultat(0, 5, 2, None))

    def test_epuisement_exact(self):
        self.assertEqual(resolve(10, 5, ['O', 'D']), Resultat(0, 0, 2, None))

    def test_pa_seuls_insuffisants(self):
        for pas, pa in (('O', 3), ('D', 5)):
            with self.subTest(pas=pas):
                self.assertEqual(
                    resolve(pa, 10, [pas]), Resultat(pa, 10, 0, 'PA insuffisants')
                )

    def test_energie_seule_insuffisante(self):
        for pas, energie in (('O', 1), ('D', 2)):
            with self.subTest(pas=pas):
                self.assertEqual(
                    resolve(10, energie, [pas]),
                    Resultat(10, energie, 0, 'énergie insuffisante'),
                )

    def test_pa_et_energie_insuffisants(self):
        self.assertEqual(
            resolve(3, 1, ['O']), Resultat(3, 1, 0, 'PA et énergie insuffisants')
        )

    def test_refus_pa_annule_un_pas_ulterieur_realisable(self):
        # Après le premier O, il reste 5 PA : D est refusé, un O serait possible.
        self.assertEqual(resolve(5, 18, ['O']), Resultat(1, 16, 1, None))
        self.assertEqual(
            resolve(9, 20, ['O', 'D', 'O']), Resultat(5, 18, 1, 'PA insuffisants')
        )

    def test_refus_energie_annule_un_pas_ulterieur_realisable(self):
        # Après le premier O, il reste 2 énergie : D est refusé, un O serait possible.
        self.assertEqual(resolve(16, 2, ['O']), Resultat(12, 0, 1, None))
        self.assertEqual(
            resolve(20, 4, ['O', 'D', 'O']),
            Resultat(16, 2, 1, 'énergie insuffisante'),
        )

    def test_sequence_vide(self):
        for pas in ([], ()):
            with self.subTest(pas=pas):
                self.assertEqual(resolve(7, 3, pas), Resultat(7, 3, 0, None))
        self.assertEqual(resolve(0, 0, []), Resultat(0, 0, 0, None))

    def test_sequence_fournie_non_modifiee(self):
        pas = ['O', 'D', 'O']
        resolve(9, 20, pas)
        self.assertEqual(pas, ['O', 'D', 'O'])

    def test_ressources_invalides(self):
        for valeur in (-1, 1.5, '10', None, True, False):
            with self.subTest(pa=valeur), self.assertRaises(ValueError):
                resolve(valeur, 10, [])
            with self.subTest(energie=valeur), self.assertRaises(ValueError):
                resolve(10, valeur, [])

    def test_sequences_invalides(self):
        for pas in (None, 'OD', 4, {'O'}, {'O': 1}, iter(['O'])):
            with self.subTest(pas=pas), self.assertRaises(ValueError):
                resolve(10, 10, pas)

    def test_pas_invalides(self):
        for pas in ('X', 'o', '', 'OD', 1, None, ['O']):
            with self.subTest(pas=pas), self.assertRaises(ValueError):
                resolve(10, 10, [pas])

    def test_invalidite_prioritaire_sur_refus(self):
        # Le premier pas serait refusé, mais la séquence entière est validée avant.
        with self.assertRaises(ValueError):
            resolve(0, 0, ['O', 'X'])


if __name__ == '__main__':
    unittest.main()
