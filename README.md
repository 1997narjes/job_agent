 🎯 Job Application Multi-Agent

Système multi-agents qui analyse des offres d'emploi
et génère automatiquement un CV adapté + lettre de motivation.

## Comment ça marche

Agent 1 → Analyse l'offre d'emploi
Agent 2 → Adapte ton CV
Agent 3 → Écrit la lettre de motivation

## Installation

pip install groq python-dotenv

## Configuration

1. Crée un fichier .env
2. Ajoute ta clé: GROQ_API_KEY=ta_cle
3. Ajoute ton CV dans mon_cv.txt

## Lancer

python job_agent.py

## Technologies

- Python 3.11
- Groq API
- LLaMA 3.3 70B
- Multi-Agent System