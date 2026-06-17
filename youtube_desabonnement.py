from __future__ import annotations

import sys
import argparse
import logging
from typing import List, Dict, Any

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google_auth_oauthlib.flow import InstalledAppFlow

# Scope autorisé pour supprimer des abonnements
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]
API_SERVICE_NAME = "youtube"
API_VERSION = "v3"


def get_authenticated_service(client_secrets_file: str):
    """
    Ouvre le flux OAuth avec le fichier JSON Google Cloud.
    """
    flow = InstalledAppFlow.from_client_secrets_file(client_secrets_file, SCOPES)

    # Compatibilité : on préfère le navigateur local si disponible,
    # sinon on retombe sur la saisie console.
    if hasattr(flow, "run_local_server"):
        credentials = flow.run_local_server(port=0)
    else:
        credentials = flow.run_console()

    return build(API_SERVICE_NAME, API_VERSION, credentials=credentials)


def list_my_subscriptions(youtube) -> List[Dict[str, Any]]:
    """
    Récupère tous les abonnements du compte connecté.
    """
    subscriptions: List[Dict[str, Any]] = []
    page_token = None

    while True:
        request = youtube.subscriptions().list(
            part="snippet",
            mine=True,
            maxResults=50,
            pageToken=page_token
        )
        response = request.execute()

        items = response.get("items", [])
        subscriptions.extend(items)

        page_token = response.get("nextPageToken")
        if not page_token:
            break

    return subscriptions


def ask_yes_no(prompt: str) -> bool:
    """Demande oui/non à l'utilisateur."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("o", "oui", "y", "yes"):
            return True
        if answer in ("n", "non", ""):
            return False
        print("Réponse invalide. Tape 'o' pour oui ou 'n' pour non.")


def unsubscribe_interactively(
    youtube, subscriptions: List[Dict[str, Any]], *, dry_run: bool = False, yes_all: bool = False
) -> None:
    """
    Affiche les abonnements puis propose le désabonnement un par un.
    Arguments:
    - dry_run: n'exécute pas les suppressions, affiche seulement ce qui serait fait
    - yes_all: ne demande pas de confirmation et supprime tous les abonnements
    """
    if not subscriptions:
        print("Aucun abonnement trouvé.")
        return

    print(f"\n{len(subscriptions)} abonnement(s) trouvé(s) :\n")

    for index, sub in enumerate(subscriptions, start=1):
        snippet = sub.get("snippet", {})
        title = snippet.get("title", "Sans titre")
        channel_id = snippet.get("resourceId", {}).get("channelId", "inconnu")
        subscription_id = sub.get("id", "")

        print(f"[{index}] {title}")
        print(f"    Channel ID      : {channel_id}")
        print(f"    Subscription ID : {subscription_id}")

        if not subscription_id:
            print("    Impossible de supprimer : ID d'abonnement manquant.\n")
            continue

        do_unsubscribe = yes_all or (not dry_run and ask_yes_no("    Se désabonner ? [o/N] : "))

        if dry_run:
            print("    (dry-run) → Pas de suppression effectuée.\n")
            continue

        if do_unsubscribe:
            try:
                youtube.subscriptions().delete(id=subscription_id).execute()
                print("    ✅ Désabonnement effectué.\n")
            except HttpError as e:
                print(f"    ❌ Erreur API : {e}\n")
        else:
            print("    ↷ Abonnement conservé.\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Lister les abonnements YouTube et proposer de s'en désabonner interactif"
    )
    parser.add_argument("client_secrets", help="Chemin vers le fichier client_secret.json")
    parser.add_argument("--dry-run", action="store_true", help="Ne pas exécuter les suppressions")
    parser.add_argument("--yes-all", action="store_true", help="Se désabonner sans confirmation")
    parser.add_argument("--verbose", action="store_true", help="Afficher des logs supplémentaires")

    args = parser.parse_args()

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO)

    try:
        youtube = get_authenticated_service(args.client_secrets)
        try:
            subscriptions = list_my_subscriptions(youtube)
        except HttpError as e:
            print(f"Erreur lors de la récupération des abonnements : {e}")
            sys.exit(1)

        unsubscribe_interactively(youtube, subscriptions, dry_run=args.dry_run, yes_all=args.yes_all)
    except FileNotFoundError:
        print(f"Fichier introuvable : {args.client_secrets}")
        sys.exit(1)
    except HttpError as e:
        print(f"Erreur YouTube API : {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Erreur : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()