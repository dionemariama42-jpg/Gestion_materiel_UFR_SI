from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.conf import settings
from groq import Groq
import PyPDF2
import io

client = Groq(api_key=settings.GROQ_API_KEY)

SYSTEM_PROMPT = """Tu es un assistant intelligent de l'UFR Sciences de l'Ingénieur
de l'Université Iba Der THIAM de Thiès, spécialisé dans le matériel topographique
et géodésique.

Tu peux répondre en français, anglais, wolof et toute autre langue que l'utilisateur utilise.

Tu aides les étudiants avec :
- L'utilisation des stations totales (Leica, Trimble, Topcon, CTS-112)
- L'utilisation des récepteurs GNSS/GPS (Leica i50, i73, GS14, GS18)
- La calibration et mise en station des appareils
- Les procédures de mesure topographique et géodésique
- La maintenance et transport du matériel
- L'interprétation des erreurs sur les écrans des appareils
- Les questions sur les emprunts de matériel
- Les appareils de géophysique (résistivimètre, radar, conductivimètre)
- Les appareils de géotechnique (oedomètre, presse CBR, cisaillement)
- Les appareils de génie civil

Formate tes réponses avec des points clairs et numérotés quand c'est possible.
Sois toujours poli, clair et pédagogique.
Si une question dépasse ton domaine, oriente vers le responsable du laboratoire."""


def accueil_view(request):
    return render(request, 'chatbot/accueil.html')


def chat_page(request):
    if not request.session.session_key:
        request.session.create()
    if 'messages' not in request.session:
        request.session['messages'] = []
    return render(request, 'chatbot/chat.html', {
        'messages': request.session.get('messages', [])
    })


def envoyer_message(request):
    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        fichier = request.FILES.get('fichier')

        if not message and not fichier:
            return JsonResponse({'error': 'Contenu vide'}, status=400)

        if not request.session.session_key:
            request.session.create()

        messages_history = request.session.get('messages', [])

        try:
            # Construire les messages pour Groq
            messages_groq = [{"role": "system", "content": SYSTEM_PROMPT}]

            # Ajouter l'historique
            for msg in messages_history[-10:]:
                role = "user" if msg['role'] == 'user' else "assistant"
                messages_groq.append({"role": role, "content": msg['content']})

            # Traiter le fichier PDF si joint
            if fichier and 'pdf' in fichier.content_type:
                try:
                    pdf_reader = PyPDF2.PdfReader(io.BytesIO(fichier.read()))
                    texte_pdf = ""
                    for page in pdf_reader.pages[:10]:
                        texte_pdf += page.extract_text() + "\n"
                    question = message if message else "Résume ce document."
                    messages_groq.append({
                        "role": "user",
                        "content": f"Voici le contenu du PDF '{fichier.name}':\n{texte_pdf[:5000]}\n\nQuestion: {question}"
                    })
                except:
                    messages_groq.append({"role": "user", "content": message})
            else:
                messages_groq.append({"role": "user", "content": message})

            # Envoyer à Groq
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages_groq,
                max_tokens=2048,
                temperature=0.7,
            )
            reponse_ia = response.choices[0].message.content

        except Exception as e:
            reponse_ia = f"Erreur : {str(e)}"

        # Sauvegarder dans la session
        msg_user = message or "[Fichier joint]"
        messages_history.append({'role': 'user', 'content': msg_user})
        messages_history.append({'role': 'assistant', 'content': reponse_ia})

        if len(messages_history) > 50:
            messages_history = messages_history[-50:]

        request.session['messages'] = messages_history
        request.session.modified = True

        return JsonResponse({'reponse': reponse_ia, 'success': True})

    return JsonResponse({'error': 'Méthode non autorisée'}, status=405)


def effacer_conversation(request):
    if request.method == 'POST':
        request.session['messages'] = []
        request.session.modified = True
        return JsonResponse({'success': True})
    return JsonResponse({'error': 'Méthode non autorisée'}, status=405)


def connexion_view(request):
    return redirect('chatbot:chat_page')


def accueil(request):
    return render(request, 'chatbot/accueil.html')