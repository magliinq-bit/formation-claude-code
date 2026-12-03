"""Hook de l'équipe (PreToolUse) : bloque toute commande du terminal qui touche au fichier .env.

Claude Code envoie la demande au format JSON sur l'entrée standard.
Code de sortie 2 = l'action est bloquée, et le message d'erreur est montré à Claude.
"""

import json
import sys

sys.stderr.reconfigure(encoding="utf-8")
demande = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
commande = str(demande.get("tool_input", {}).get("command", ""))

if ".env" in commande:
    print("Bloqué par le hook de l'équipe : le fichier .env est interdit.", file=sys.stderr)
    sys.exit(2)

sys.exit(0)
