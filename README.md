# AI Ticket Agent

L'API FastAPI accepte un ticket avec un `subject`, un `body` ou les deux. Elle applique des règles de triage, puis renvoie un résultat à vérifier par un humain si aucune règle ne s'applique. La décision et le contenu du ticket sont enregistrés localement dans `data/tickets.jsonl`.

L'indexation des FAQ dans Qdrant est une commande séparée. L'API ne consulte pas cet index pour trier les tickets.

## Lancer l'API

Depuis la racine du dépôt, avec [uv](https://docs.astral.sh/uv/) et Python 3.13 :

```bash
uv sync --locked --dev
uv run uvicorn ai_ticket_agent.api.main:app --reload
```

- `GET /` : accueil de l'API.
- `GET /health/` : état de l'API.
- `POST /triage/` : triage d'un ticket.
- `GET /docs` : documentation interactive FastAPI.

L'API de triage ne demande pas de clé. Pour indexer les FAQ, copier `.env.exemple` en `.env`, renseigner `LLM_API_KEY`, puis lancer `uv run python -m ai_ticket_agent.genai.ingest`. Cette commande remplace la collection Qdrant locale si des documents sont trouvés.

## Arborescence

Les fichiers `__init__.py` sont omis pour alléger la lecture.

```text
ai_ticket_agent/
├── .env.exemple                 # Modèle de fichier .env local (le .env n'est pas versionné)
├── .github/
│   └── workflows/
│       └── ci.yml               # Installation, lint et tests
├── .gitignore                   # Fichiers locaux et résultats générés à ne pas versionner
├── .python-version              # Version de Python du projet
├── README.md
├── main.py                      # Script de démonstration, ne lance pas l'API
├── pyproject.toml               # Dépendances, configuration et build
├── uv.lock                      # Versions verrouillées des dépendances
├── data/
│   ├── knowledge_base/          # FAQ Markdown utilisées pour l'indexation
│   │   ├── faq_billing.md
│   │   └── faq_technical.md
│   └── raw/
│       └── dataset.csv          # Jeu de tickets source, non utilisé par l'API actuelle
├── src/
│   └── ai_ticket_agent/
│       ├── api/
│       │   ├── main.py          # Application FastAPI et enregistrement des routes
│       │   └── routes/
│       │       ├── health.py    # Vérification de l'état de l'API
│       │       └── triage.py    # Triage par règles, repli et sauvegarde de la décision
│       ├── core/
│       │   ├── config.py        # Paramètres de l'application et de l'indexation
│       │   └── schemas.py       # Modèles d'entrée (TicketIn) et de sortie (TicketOut)
│       ├── genai/
│       │   ├── chunking.py      # Découpage des FAQ Markdown
│       │   ├── client.py        # Client SDK Google GenAI, non utilisé actuellement
│       │   ├── embedding.py     # Création du modèle d'embedding
│       │   ├── indexing.py      # Indexation des segments dans Qdrant
│       │   └── ingest.py        # Commande d'indexation des FAQ
│       ├── monitoring/
│       │   └── logger.py        # Logs console et fichier avec rotation
│       ├── storage/
│       │   └── jsonl_store.py   # Enregistrement local des tickets et des décisions
│       └── triage/
│           └── rules.py         # Règles de triage déterministes
└── tests/
    ├── unit/                    # Tests unitaires
    └── integration/             # Tests d'intégration
```

## Vérifications locales

```bash
uv run ruff check .
uv run pytest
```

## Source des données

[Customer Support Tickets (Tobi-Bueck, Hugging Face)](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets/tree/main)

Colonnes : `subject`, `body`, `answer`, `type`, `queue`, `priority`, `language`, `version`, `tag_1` à `tag_8`.
