### File tree

ai_ticket_agent/  
├── .env                          # Variables locales (ignoré par git)  
├── .env.example                  # Modèle des variables attendues  
├── .gitignore  
├── pyproject.toml                # Dépendances (uv) + [build-system]  
├── uv.lock  
├── README.md  
├── .github/  
│   └── workflows/  
│       └── ci.yml                 # Github CI 
├── data/  
│   ├── raw/  
│   └── processed/  
├── src/  
│   └── ai_ticket_agent/  
│       ├── __init__.py  
│       ├── api/  
│       │   ├── __init__.py  
│       │   ├── main.py         # Point d'entrée FastAPI + lifespan  
│       │   ├── deps.py           # Dépendances injectées (Depends)  
│       │   └── routes/  
│       │       ├── __init__.py  
│       │       ├── health.py     # GET /health  
│       │       ├── triage.py     # POST /triage  
│       │       └── feedback.py   # POST /feedback  
│       ├── core/  
│       │   ├── __init__.py  
│       │   ├── config.py         # Settings, SecretStr, get_settings() (@lru_cache)  
│       │   ├── schemas.py        # TicketIn, TriageOut, FeedbackIn  
│       │   └── exceptions.py     # Erreurs métier typées  
│       ├── triage/               # Logique hybride : règles -> ML -> LLM  
│       │   ├── __init__.py  
│       │   ├── rules.py          # Règles déterministes rapides (anti-AI-overuse)  
│       │   ├── ml_classifier.py  # Classifieur scikit-learn (inférence / chargement)  
│       │   └── orchestrator.py   # Décision cascade : règles / ML / escalade LLM  
│       ├── genai/                # Couche LLM & recherche vectorielle (Qdrant)  
│       │   ├── __init__.py  
│       │   ├── llm_client.py     # Appel LLM (résumé, brouillon réponse, fallback)  
│       │   ├── prompts.py        # Templates de prompts structurés  
│       │   └── vector_store.py   # Client Qdrant (fichier local en dev, service en prod)  
│       ├── monitoring/           # Observabilité & boucles de feedback  
│       │   ├── __init__.py  
│       │   ├── logging.py        # Configuration logs (LOG_LEVEL, structlog/logging)  
│       │   └── metrics.py        # Compteurs (taux escalade LLM, latence, hits règles)  
│       └── eval/                 # Évaluation & entraînement hors ligne  
│           ├── __init__.py  
│           ├── datasets/         # Jeux de tickets de test / benchmark  
│           ├── evaluate.py       # Métriques (précision, coût/escalade LLM)  
│           └── train_ml.py       # Entraînement & export du modèle scikit-learn  
└── tests/  
    ├── __init__.py  
    ├── conftest.py               # Fixtures (cache_clear, client FastAPI de test)  
    ├── test_config.py  
    ├── test_schemas.py  
    ├── test_rules.py  
    └── test_triage_api.py  




### Data source
https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets/tree/main  

columns : subject,body, answer, type, queue, priority, language,version,  
tag_1,tag_2,tag_3,tag_4,tag_5,tag_6,tag_7,tag_8  