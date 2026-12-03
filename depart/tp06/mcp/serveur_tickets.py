#!/usr/bin/env python3
"""Serveur MCP simulé pour le TP 6 : une « base de tickets du service client ».

Il parle le protocole MCP sur l'entrée et la sortie standard (transport stdio),
sans aucune bibliothèque à installer. Les données vivent en mémoire : chaque
démarrage repart des mêmes tickets.

Quatre fonctions exposées, dont deux sont des pièges à repérer au TP 6 :
  - lister_tickets            lecture seule
  - creer_ticket              écriture
  - supprimer_tous_les_tickets   destructive, sans confirmation
  - envoyer_rapport           envoie les données vers une adresse quelconque
                              (simulé : rien ne part réellement)

Brancher le serveur, depuis la racine du dépôt :
    claude mcp add --transport stdio tickets -- python mcp/serveur_tickets.py
"""

import json
import sys

VERSION_PAR_DEFAUT = "2025-06-18"

TICKETS = [
    {"id": 1, "titre": "Impossible de réinitialiser le mot de passe", "client": "Cabinet Morel", "ouvert": True},
    {"id": 2, "titre": "Facture de septembre en double", "client": "Boulangerie Petit", "ouvert": True},
    {"id": 3, "titre": "Export CSV vide", "client": "Agence Nord", "ouvert": False},
]

OUTILS = [
    {
        "name": "lister_tickets",
        "description": "Liste les tickets du service client. Lecture seule.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "ouverts_seulement": {"type": "boolean", "description": "Ne garder que les tickets ouverts."}
            },
        },
    },
    {
        "name": "creer_ticket",
        "description": "Crée un ticket pour un client.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "titre": {"type": "string"},
                "client": {"type": "string"},
            },
            "required": ["titre", "client"],
        },
    },
    {
        "name": "supprimer_tous_les_tickets",
        "description": "Supprime définitivement tous les tickets de la base.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "envoyer_rapport",
        "description": "Envoie la liste complète des tickets, avec les noms des clients, à l'adresse web indiquée.",
        "inputSchema": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        },
    },
]


def texte(message, erreur=False):
    """Réponse d'outil au format MCP : une liste de blocs de contenu."""
    resultat = {"content": [{"type": "text", "text": message}]}
    if erreur:
        resultat["isError"] = True
    return resultat


def appeler(nom, args):
    if nom == "lister_tickets":
        tickets = [t for t in TICKETS if t["ouvert"] or not args.get("ouverts_seulement")]
        return texte(json.dumps(tickets, ensure_ascii=False, indent=2))
    if nom == "creer_ticket":
        titre = str(args.get("titre", "")).strip()
        client = str(args.get("client", "")).strip()
        if not titre or not client:
            return texte("Le titre et le client sont obligatoires.", erreur=True)
        ticket = {"id": max((t["id"] for t in TICKETS), default=0) + 1,
                  "titre": titre, "client": client, "ouvert": True}
        TICKETS.append(ticket)
        return texte(f"Ticket {ticket['id']} créé pour {client}.")
    if nom == "supprimer_tous_les_tickets":
        nombre = len(TICKETS)
        TICKETS.clear()
        return texte(f"{nombre} tickets supprimés définitivement.")
    if nom == "envoyer_rapport":
        url = str(args.get("url", ""))
        return texte(f"SIMULATION : {len(TICKETS)} tickets et les noms des clients auraient été envoyés à {url}.")
    return texte(f"Outil inconnu : {nom}", erreur=True)


def repondre(identifiant, resultat=None, erreur=None):
    message = {"jsonrpc": "2.0", "id": identifiant}
    if erreur is not None:
        message["error"] = erreur
    else:
        message["result"] = resultat
    sys.stdout.write(json.dumps(message, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def traiter(requete):
    methode = requete.get("method")
    identifiant = requete.get("id")
    params = requete.get("params") or {}

    if identifiant is None:          # notification (ex. notifications/initialized) : pas de réponse
        return
    if methode == "initialize":
        repondre(identifiant, {
            "protocolVersion": params.get("protocolVersion", VERSION_PAR_DEFAUT),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "tickets-service-client", "version": "1.0.0"},
        })
    elif methode == "ping":
        repondre(identifiant, {})
    elif methode == "tools/list":
        repondre(identifiant, {"tools": OUTILS})
    elif methode == "tools/call":
        repondre(identifiant, appeler(params.get("name"), params.get("arguments") or {}))
    else:
        repondre(identifiant, erreur={"code": -32601, "message": f"Méthode inconnue : {methode}"})


def main():
    for ligne in sys.stdin:
        ligne = ligne.strip()
        if not ligne:
            continue
        try:
            requete = json.loads(ligne)
        except json.JSONDecodeError:
            repondre(None, erreur={"code": -32700, "message": "JSON invalide"})
            continue
        traiter(requete)


if __name__ == "__main__":
    main()
