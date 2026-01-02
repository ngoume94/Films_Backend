import os
from dotenv import load_dotenv

load_dotenv()

class MovieConfig:
    """Classe de configuration contenant des arguments pour le client SDK.
    Contient la configuration de l'URL de base et du backoff progressif.
    """
    
    movie_base_url: str
    movie_backoff: bool
    movie_backoff_max_time: int

    def __init__(
        self,
        movie_base_url: str = None,
        backoff: bool = True,
        backoff_max_time: int = 30,
    ):
        """Constructeur pour la classe de configuration.

        Args:
            movie_base_url (optional): L'URL de base à utiliser pour tous les appels d'API.
            backoff: Détermine si le SDK doit réessayer l'appel en cas d'erreur.
            backoff_max_time: Le nombre maximal de secondes de tentatives.
        """
        
        # Récupère l'URL soit par l'argument, soit par la variable d'environnement
        self.movie_base_url = movie_base_url or os.getenv("MOVIE_API_BASE_URL")
        
        print(f"MOVIE_API_BASE_URL in MovieConfig init: {self.movie_base_url}")

        if not self.movie_base_url:
            raise ValueError(
                "L'URL de base est requise. Définissez la variable d'environnement MOVIE_API_BASE_URL."
            )

        self.movie_backoff = backoff
        self.movie_backoff_max_time = backoff_max_time

    def __str__(self):
        """Fonction pour renvoyer le contenu de l'objet pour la journalisation."""
        return (f"Base URL: {self.movie_base_url} | "
                f"Backoff: {self.movie_backoff} | "
                f"Max Time: {self.movie_backoff_max_time}s")