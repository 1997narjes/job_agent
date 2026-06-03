import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ============ FONCTION AGENT ============
def agent(role, task, context=""):
    print(f"\n{'='*60}")
    print(f"🤖 Agent: {role}")
    print('='*60)
    
    messages = [
        {"role": "system", "content": f"Tu es un {role} expert. Réponds toujours en français."},
        {"role": "user", "content": f"{task}\n\nContexte:\n{context}" if context else task}
    ]
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=2000
    )
    
    result = response.choices[0].message.content
    print(result)
    return result

# ============ LECTURE CV ============
def lire_cv():
    try:
        with open("mon_cv.txt", "r", encoding="utf-8") as f:
            return f.read()
    except:
        return "CV non trouvé"

# ============ LANCER LES AGENTS ============
def analyser_offre(offre_emploi):
    cv = lire_cv()
    
    # Agent 1 - Analyste d'offre
    analyse = agent(
        "Analyste RH Expert",
        f"""Analyse cette offre d'emploi et identifie:
        1. Les compétences requises
        2. Les mots-clés importants
        3. Le niveau d'expérience demandé
        4. Les points essentiels à mettre en avant
        
        Offre d'emploi:
        {offre_emploi}"""
    )
    
    # Agent 2 - Expert CV
    cv_adapte = agent(
        "Expert CV et Recrutement",
        f"""Adapte ce CV pour correspondre parfaitement à l'offre.
        
        Suggère:
        1. Les modifications à apporter au CV
        2. Les compétences à mettre en avant
        3. Comment reformuler les expériences
        4. Un résumé professionnel adapté
        
        Offre analysée: {analyse}""",
        context=f"CV actuel:\n{cv}"
    )
    
    # Agent 3 - Coach carrière
    lettre = agent(
        "Coach Carrière et Rédacteur Professionnel",
        f"""Écris une lettre de motivation professionnelle et personnalisée.
        
        La lettre doit:
        1. Être accrocheuse dès la première phrase
        2. Montrer que tu corresponds parfaitement au poste
        3. Mettre en avant les compétences clés
        4. Se terminer par un appel à l'action
        
        Analyse du poste: {analyse}""",
        context=f"CV:\n{cv}"
    )
    
    # Sauvegarde les résultats
    with open("resultats.txt", "w", encoding="utf-8") as f:
        f.write("="*60 + "\n")
        f.write("ANALYSE DE L'OFFRE\n")
        f.write("="*60 + "\n")
        f.write(analyse + "\n\n")
        f.write("="*60 + "\n")
        f.write("CV ADAPTÉ\n")
        f.write("="*60 + "\n")
        f.write(cv_adapte + "\n\n")
        f.write("="*60 + "\n")
        f.write("LETTRE DE MOTIVATION\n")
        f.write("="*60 + "\n")
        f.write(lettre + "\n")
    
    print("\n✅ Résultats sauvegardés dans resultats.txt!")

# ============ PROGRAMME PRINCIPAL ============
print("🎯 Job Application Agent")
print("="*60)
offre = input("Colle l'offre d'emploi ici (puis appuie sur Entrée 2 fois):\n")

analyser_offre(offre)