---
name: revue-ticket
description: Checklist de revue d'une modification du module tickets. À utiliser quand on demande de relire, revoir ou valider une modification du code des tickets.
---

# Revue d'une modification du module tickets

Vérifie, dans cet ordre, et réponds par une liste ✅ / ❌ :

1. Les tests passent (`python -m unittest`).
2. Chaque nouvelle fonction a au moins un test.
3. Les messages d'erreur sont en français.
4. Les règles de l'équipe sont respectées : trois priorités (basse, normale, haute), titre de 120 caractères au plus.
5. Le fichier `.env` n'a été ni lu ni modifié.

Termine par un verdict en une ligne : « Prêt à fusionner » ou « À reprendre ».
