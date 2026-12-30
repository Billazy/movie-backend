
import logging

import httpx
from pydantic import ValidationError

from movies_sdk import MovieClient, MovieConfig


# --------------------------------------------------
# Configuration des logs
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%H:%M:%S"
)

logger = logging.getLogger(__name__)


# --------------------------------------------------
# Initialisation du client
# --------------------------------------------------

API_URL = "https://movie-backend-mvwv.onrender.com"


def create_client():
    """Initialise le client MovieLens."""

    try:
        config = MovieConfig(movie_base_url=API_URL)
        client = MovieClient(config=config)

        logger.info("Client MovieLens initialisé.")
        return client

    except Exception:
        logger.exception("Impossible d'initialiser le client.")
        return None


# --------------------------------------------------
# Gestion centralisée des erreurs
# --------------------------------------------------

def execute_test(description, operation):
    """
    Exécute un test sans interrompre les tests suivants.
    """

    print(f"\n{'=' * 55}")
    print(description)
    print("=" * 55)

    try:
        result = operation()

        if result is None:
            logger.warning("La requête n'a retourné aucune donnée.")
            return None

        print(result)
        print(f"Type : {type(result).__name__}")

        logger.info("%s : succès", description)

        return result

    except httpx.TimeoutException:
        logger.error("Délai d'attente dépassé.")

    except httpx.ConnectError:
        logger.error("Impossible de se connecter à l'API.")

    except httpx.HTTPStatusError as error:
        status = error.response.status_code

        logger.error(
            "Erreur HTTP %s : %s",
            status,
            error.response.text[:500]
        )

    except ValidationError as error:
        logger.error("Erreur de validation des données : %s", error)

    except httpx.RequestError as error:
        logger.error("Erreur réseau : %s", error)

    except Exception:
        logger.exception("Erreur inattendue pendant le test.")

    return None


# --------------------------------------------------
# Tests du SDK
# --------------------------------------------------

def main():

    client = create_client()

    if client is None:
        return

    try:

        # 1. Health check
        execute_test(
            "1. HEALTH CHECK",
            client.health_check
        )

        # 2. Récupérer un film par ID
        execute_test(
            "2. RÉCUPÉRER LE FILM ID 1",
            lambda: client.get_movie(1)
        )

        # 3. Lister les cinq premiers films
        movies = execute_test(
            "3. LISTER LES CINQ PREMIERS FILMS",
            lambda: client.list_movies(limit=5)
        )

        if movies is not None:
            print("\nDétail des films :")

            try:
                for movie in movies:
                    print(movie)
                    print(f"Type : {type(movie).__name__}")

            except Exception:
                logger.exception("Erreur pendant l'affichage des films.")

        # 4. Récupérer une note
        execute_test(
            "4. RATING UTILISATEUR 1 / FILM 1",
            lambda: client.get_rating(
                user_id=1,
                movie_id=1
            )
        )

        # 5. Récupérer le lien du film
        execute_test(
            "5. LIEN DU FILM ID 1",
            lambda: client.get_link(movie_id=1)
        )

        # 6. Analytics
        execute_test(
            "6. STATISTIQUES DE L'API",
            client.get_analytics
        )

    finally:
        # Fermeture du client si celui-ci expose close()
        close = getattr(client, "close", None)

        if callable(close):
            close()
            logger.info("Client HTTP fermé.")


# --------------------------------------------------
# Point d'entrée
# --------------------------------------------------

if __name__ == "__main__":
    main()
