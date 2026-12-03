"""Gestion de tickets en mémoire : créer, lister, fermer."""

from dataclasses import dataclass, field
from datetime import datetime

PRIORITES = ("basse", "normale", "haute")
TITRE_MAX = 120


@dataclass
class Ticket:
    id: int
    titre: str
    priorite: str = "normale"
    ouvert: bool = True
    cree_le: datetime = field(default_factory=datetime.now)


class TicketStore:
    def __init__(self):
        self._tickets: dict[int, Ticket] = {}
        self._prochain_id = 1

    def creer(self, titre: str, priorite: str = "normale") -> Ticket:
        titre = titre.strip()
        if not titre:
            raise ValueError("Le titre ne peut pas être vide.")
        if len(titre) > TITRE_MAX:
            raise ValueError(f"Le titre dépasse {TITRE_MAX} caractères.")
        if priorite not in PRIORITES:
            raise ValueError(f"Priorité inconnue : {priorite}")
        ticket = Ticket(id=self._prochain_id, titre=titre, priorite=priorite)
        self._tickets[ticket.id] = ticket
        self._prochain_id += 1
        return ticket

    def lister(self, inclure_fermes: bool = False) -> list[Ticket]:
        tickets = list(self._tickets.values())
        if not inclure_fermes:
            tickets = [t for t in tickets if t.ouvert]
        return tickets

    def fermer(self, ticket_id: int) -> Ticket:
        if ticket_id not in self._tickets:
            raise KeyError(f"Ticket {ticket_id} introuvable.")
        ticket = self._tickets[ticket_id]
        ticket.ouvert = False
        return ticket
