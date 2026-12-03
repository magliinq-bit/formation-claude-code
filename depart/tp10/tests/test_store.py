import unittest

from tickets import TicketStore


class TestTicketStore(unittest.TestCase):
    def setUp(self):
        self.store = TicketStore()

    def test_creer_attribue_des_id_croissants(self):
        premier = self.store.creer("Bouton cassé")
        second = self.store.creer("Page lente")
        self.assertEqual((premier.id, second.id), (1, 2))

    def test_titre_vide_refuse(self):
        with self.assertRaises(ValueError):
            self.store.creer("   ")

    def test_titre_de_120_caracteres_accepte(self):
        self.assertEqual(len(self.store.creer("a" * 120).titre), 120)

    def test_titre_de_121_caracteres_refuse(self):
        with self.assertRaises(ValueError):
            self.store.creer("a" * 121)

    def test_priorite_inconnue_refusee(self):
        with self.assertRaises(ValueError):
            self.store.creer("Bug", priorite="urgente")

    def test_liste_par_defaut_sans_les_fermes(self):
        ticket = self.store.creer("Bug")
        self.store.fermer(ticket.id)
        self.assertEqual(self.store.lister(), [])

    def test_liste_complete_sur_demande(self):
        ticket = self.store.creer("Bug")
        self.store.fermer(ticket.id)
        self.assertEqual(self.store.lister(inclure_fermes=True), [ticket])

    def test_fermer_un_ticket_inexistant(self):
        with self.assertRaises(KeyError):
            self.store.fermer(99)


if __name__ == "__main__":
    unittest.main()
