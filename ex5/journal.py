from datetime import datetime

class JournalTaches:
    def __enter__(self):
        self._fichier = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        self._fichier.write(f"{datetime.now().isoformat()} - {tache}\n")

    def __exit__(self, exc_type, exc, tb):
        self._fichier.close()

    @classmethod
    def lire(cls):
        with open("journal.txt", "r", encoding="utf-8") as f:
            for ligne in reversed(f.readlines()):
                print(ligne.strip())
