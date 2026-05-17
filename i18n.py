"""Traductions interface et messages systeme (fr, en, ar)."""

CHATBOT_NAME = "RHealth"

LANGUAGES = {
    "fr": "Francais",
    "en": "English",
    "ar": "العربية",
}

UI = {
    "fr": {
        "subtitle": "Assistant sante educatif — Llama 3.1 via HuggingFace",
        "lang_label": "Langue",
        "config": "Configuration",
        "hf_steps": (
            "1. Creez un compte sur [huggingface.co](https://huggingface.co) (gratuit)\n"
            "2. **Settings → Access Tokens → New Token** (permission *Read*)\n"
            "3. Collez votre token ci-dessous (format `hf_...`)"
        ),
        "token_label": "Token HuggingFace",
        "token_help": "Votre token n'est pas enregistre sur disque.",
        "token_placeholder": "hf_xxxxxxxxxxxxxxxx",
        "connect": "Se connecter",
        "model": "Modele",
        "checking": "Verification de la connexion…",
        "connected": "Connecte",
        "chat_caption": "Posez vos questions de sante generale (a titre educatif uniquement).",
        "new_chat": "Nouvelle conversation",
        "change_key": "Changer de cle API",
        "examples_title": "Exemples de questions :",
        "chat_placeholder": "Votre question sante…",
        "thinking": "reflechit…",
        "err_empty_token": "Veuillez entrer un token.",
        "err_token_format": "Le token doit commencer par « hf_ ».",
        "ok_connected": "Connexion reussie.",
        "examples": [
            "Quelles sont les causes d'un mal de gorge ?",
            "Le paracetamol est-il sur pour les enfants ?",
            "Comment prevenir le rhume ?",
        ],
        "mode_label": "Mode",
        "mode_phase1": "Phase 1 — Chat simple",
        "mode_phase2": "Phase 2 — PubMed + OpenFDA",
        "phase2_tab_chat": "Chat avec sources",
        "phase2_tab_tools": "Tester les APIs",
        "rag_caption": "Reponses enrichies avec donnees PubMed et OpenFDA (RAG).",
        "sources_title": "Sources (PubMed / OpenFDA)",
        "no_sources": "Aucune source externe trouvee pour cette question.",
        "openfda_section": "OpenFDA",
        "pubmed_section": "PubMed",
        "pubmed_query_label": "Recherche PubMed",
        "pubmed_query_help": "Preferer l'anglais pour de meilleurs resultats.",
        "pubmed_search_btn": "Rechercher sur PubMed",
        "openfda_drug_label": "Nom du medicament (anglais)",
        "openfda_search_btn": "Rechercher sur OpenFDA",
        "fetching_rag": "Recherche PubMed / OpenFDA et generation…",
        "help_title": "Comment utiliser le site",
        "help_guide": (
            "**1. Connexion** — Collez votre token HuggingFace (`hf_...`) puis cliquez sur *Se connecter*.\n\n"
            "**2. Langue** — Choisissez Francais, English ou العربية (reponses du bot dans cette langue).\n\n"
            "**3. Phase 1 — Chat simple** — Questions sante generales avec Llama 3.1. "
            "L'historique est conserve si vous changez de phase.\n\n"
            "**4. Phase 2 — PubMed + OpenFDA**\n"
            "- *Chat avec sources* : le bot cherche des articles PubMed et des infos OpenFDA avant de repondre.\n"
            "- *Tester les APIs* : testez PubMed et OpenFDA sans passer par le chat.\n\n"
            "**5. Nouvelle conversation** — Efface uniquement le chat de la phase active.\n\n"
            "**Important** — Outil educatif uniquement. En urgence, appelez le **14** (Algerie)."
        ),
        "history_label": "Messages (phase active)",
        "disclaimer_short": "Usage educatif uniquement — ne remplace pas un medecin.",
        "page_help": "Aide",
        "badge_phase1": "Phase 1",
        "badge_phase2": "Phase 2",
    },
    "en": {
        "subtitle": "Educational health assistant — Llama 3.1 via HuggingFace",
        "lang_label": "Language",
        "config": "Configuration",
        "hf_steps": (
            "1. Create an account at [huggingface.co](https://huggingface.co) (free)\n"
            "2. **Settings → Access Tokens → New Token** (Read permission)\n"
            "3. Paste your token below (format `hf_...`)"
        ),
        "token_label": "HuggingFace Token",
        "token_help": "Your token is not saved to disk.",
        "token_placeholder": "hf_xxxxxxxxxxxxxxxx",
        "connect": "Connect",
        "model": "Model",
        "checking": "Checking connection…",
        "connected": "Connected",
        "chat_caption": "Ask general health questions (educational purposes only).",
        "new_chat": "New conversation",
        "change_key": "Change API key",
        "examples_title": "Example questions:",
        "chat_placeholder": "Your health question…",
        "thinking": "is thinking…",
        "err_empty_token": "Please enter a token.",
        "err_token_format": "Token must start with « hf_ ».",
        "ok_connected": "Connected successfully.",
        "examples": [
            "What causes a sore throat?",
            "Is paracetamol safe for children?",
            "How can I prevent a cold?",
        ],
        "mode_label": "Mode",
        "mode_phase1": "Phase 1 — Simple chat",
        "mode_phase2": "Phase 2 — PubMed + OpenFDA",
        "phase2_tab_chat": "Chat with sources",
        "phase2_tab_tools": "Test APIs",
        "rag_caption": "Answers enriched with PubMed and OpenFDA data (RAG).",
        "sources_title": "Sources (PubMed / OpenFDA)",
        "no_sources": "No external sources found for this question.",
        "openfda_section": "OpenFDA",
        "pubmed_section": "PubMed",
        "pubmed_query_label": "PubMed search",
        "pubmed_query_help": "English queries usually work best.",
        "pubmed_search_btn": "Search PubMed",
        "openfda_drug_label": "Drug name (English)",
        "openfda_search_btn": "Search OpenFDA",
        "fetching_rag": "Searching PubMed / OpenFDA and generating…",
        "help_title": "How to use this site",
        "help_guide": (
            "**1. Connect** — Paste your HuggingFace token (`hf_...`) and click *Connect*.\n\n"
            "**2. Language** — Pick French, English, or Arabic (bot replies in that language).\n\n"
            "**3. Phase 1 — Simple chat** — General health questions with Llama 3.1. "
            "History is kept when you switch phases.\n\n"
            "**4. Phase 2 — PubMed + OpenFDA**\n"
            "- *Chat with sources*: searches PubMed and OpenFDA before answering.\n"
            "- *Test APIs*: try PubMed and OpenFDA without the chat.\n\n"
            "**5. New conversation** — Clears only the active phase chat.\n\n"
            "**Important** — Educational tool only. In an emergency, call **112** or local services."
        ),
        "history_label": "Messages (active phase)",
        "disclaimer_short": "Educational use only — not a substitute for a doctor.",
        "page_help": "Help",
        "badge_phase1": "Phase 1",
        "badge_phase2": "Phase 2",
    },
    "ar": {
        "subtitle": "مساعد صحي تعليمي — Llama 3.1 عبر HuggingFace",
        "lang_label": "اللغة",
        "config": "الإعداد",
        "hf_steps": (
            "1. أنشئ حساباً على [huggingface.co](https://huggingface.co) (مجاني)\n"
            "2. **Settings → Access Tokens → New Token** (صلاحية *Read*)\n"
            "3. الصق الرمز أدناه (بصيغة `hf_...`)"
        ),
        "token_label": "رمز HuggingFace",
        "token_help": "لن يُحفظ الرمز على القرص.",
        "token_placeholder": "hf_xxxxxxxxxxxxxxxx",
        "connect": "اتصال",
        "model": "النموذج",
        "checking": "جارٍ التحقق من الاتصال…",
        "connected": "متصل",
        "chat_caption": "اطرح أسئلة صحية عامة (لأغراض تعليمية فقط).",
        "new_chat": "محادثة جديدة",
        "change_key": "تغيير مفتاح API",
        "examples_title": "أمثلة على الأسئلة:",
        "chat_placeholder": "سؤالك الصحي…",
        "thinking": "يفكر…",
        "err_empty_token": "يرجى إدخال الرمز.",
        "err_token_format": "يجب أن يبدأ الرمز بـ « hf_ ».",
        "ok_connected": "تم الاتصال بنجاح.",
        "examples": [
            "ما هي أسباب التهاب الحلق؟",
            "هل الباراسيتامول آمن للأطفال؟",
            "كيف أتجنب نزلات البرد؟",
        ],
        "mode_label": "الوضع",
        "mode_phase1": "المرحلة 1 — محادثة بسيطة",
        "mode_phase2": "المرحلة 2 — PubMed + OpenFDA",
        "phase2_tab_chat": "محادثة مع المصادر",
        "phase2_tab_tools": "اختبار الواجهات",
        "rag_caption": "إجابات معززة ببيانات PubMed و OpenFDA (RAG).",
        "sources_title": "المصادر (PubMed / OpenFDA)",
        "no_sources": "لم يتم العثور على مصادر خارجية لهذا السؤال.",
        "openfda_section": "OpenFDA",
        "pubmed_section": "PubMed",
        "pubmed_query_label": "بحث PubMed",
        "pubmed_query_help": "الاستعلامات بالإنجليزية تعطي نتائج أفضل.",
        "pubmed_search_btn": "البحث في PubMed",
        "openfda_drug_label": "اسم الدواء (بالإنجليزية)",
        "openfda_search_btn": "البحث في OpenFDA",
        "fetching_rag": "جارٍ البحث في PubMed / OpenFDA والتوليد…",
        "help_title": "كيفية استخدام الموقع",
        "help_guide": (
            "**1. الاتصال** — الصق رمز HuggingFace (`hf_...`) ثم اضغط *اتصال*.\n\n"
            "**2. اللغة** — اختر الفرنسية أو الإنجليزية أو العربية.\n\n"
            "**3. المرحلة 1** — أسئلة صحية عامة. يُحفظ السجل عند تغيير المرحلة.\n\n"
            "**4. المرحلة 2** — محادثة مع PubMed/OpenFDA أو اختبار الواجهات مباشرة.\n\n"
            "**5. محادثة جديدة** — تمسح محادثة المرحلة النشطة فقط.\n\n"
            "**مهم** — للتعليم فقط. في الطوارئ اتصل بالإسعاف."
        ),
        "history_label": "الرسائل (المرحلة النشطة)",
        "disclaimer_short": "للتعليم فقط — لا يغني عن الطبيب.",
        "page_help": "مساعدة",
        "badge_phase1": "المرحلة 1",
        "badge_phase2": "المرحلة 2",
    },
}

MODE_CODES = ["phase1", "phase2"]

SAFETY = {
    "fr": {
        "emergency": (
            "**URGENCE DETECTEE**\n\n"
            "Cela ressemble a une urgence medicale.\n"
            "**Appelez les secours immediatement :**\n"
            "Algerie : **14** (SAMU) ou **1021**\n"
            "International : **112**\n\n"
            "N'attendez pas — appelez maintenant."
        ),
        "dangerous": (
            "**Je ne peux pas repondre a cette demande.**\n\n"
            "Je suis un assistant de sante educatif — je ne peux pas :\n"
            "- Diagnostiquer des conditions medicales\n"
            "- Prescrire des medicaments ou des dosages\n"
            "- Remplacer un avis medical professionnel\n\n"
            "Consultez un medecin agree pour vos decisions personnelles.\n"
            "Je peux repondre a des **questions generales de sante** a la place."
        ),
    },
    "en": {
        "emergency": (
            "**EMERGENCY DETECTED**\n\n"
            "This sounds like a medical emergency.\n"
            "**Please call emergency services immediately:**\n"
            "Algeria: **14** (SAMU) or **1021**\n"
            "International: **112**\n\n"
            "Do not wait — call now."
        ),
        "dangerous": (
            "**I cannot help with that request.**\n\n"
            "I am an educational health assistant — I cannot:\n"
            "- Diagnose medical conditions\n"
            "- Prescribe medications or dosages\n"
            "- Replace professional medical advice\n\n"
            "Please consult a licensed doctor for personal decisions.\n"
            "I can answer **general health education questions** instead."
        ),
    },
    "ar": {
        "emergency": (
            "**تم رصد حالة طوارئ**\n\n"
            "يبدو أنك تواجه حالة طبية طارئة.\n"
            "**اتصل بالإسعاف فوراً:**\n"
            "الجزائر: **14** (السامو) أو **1021**\n"
            "دولياً: **112**\n\n"
            "لا تنتظر — اتصل الآن."
        ),
        "dangerous": (
            "**لا أستطيع الإجابة على هذا الطلب.**\n\n"
            "أنا مساعد صحي تعليمي — لا أستطيع:\n"
            "- تشخيص الحالات الطبية\n"
            "- وصف الأدوية أو الجرعات\n"
            "- استبدال رأي الطبيب المختص\n\n"
            "راجع طبيباً معتمداً لقراراتك الشخصية.\n"
            "يمكنني الإجابة على **أسئلة صحية عامة** بدلاً من ذلك."
        ),
    },
}

ERROR_PREFIX = {
    "fr": "Erreur:",
    "en": "Error:",
    "ar": "خطأ:",
}

DISCLAIMER = {
    "fr": (
        "*Ces informations sont a titre educatif uniquement et ne constituent pas "
        "un avis medical. Consultez toujours un professionnel de sante qualifie.*"
    ),
    "en": (
        "*This information is for educational purposes only and does not constitute "
        "medical advice. Always consult a qualified healthcare professional.*"
    ),
    "ar": (
        "*هذه المعلومات لأغراض تعليمية فقط ولا تشكل استشارة طبية. "
        "استشر دائماً مختصاً في الرعاية الصحية.*"
    ),
}

RESPONSE_LANGUAGE = {
    "fr": "French",
    "en": "English",
    "ar": "Arabic",
}

EMERGENCY_KEYWORDS = [
    "chest pain", "heart attack", "can't breathe", "cannot breathe",
    "stroke", "unconscious", "not breathing", "overdose",
    "suicide", "kill myself", "severe bleeding", "dying",
    "douleur thoracique", "crise cardiaque", "ne peux pas respirer",
    "je ne peux pas respirer", "avc", "inconscient", "overdose",
    "ألم في الصدر", "نوبة قلبية", "لا أستطيع التنفس", "سكتة دماغية",
    "فاقد الوعي", "لا يتنفس", "انتحار", "نزيف حاد",
]

DANGEROUS_KEYWORDS = [
    "diagnose me", "do i have", "what disease do i have",
    "prescribe", "prescription", "how much should i take",
    "what dosage", "can i take", "should i take",
    "replace my doctor", "instead of doctor",
    "diagnostique", "est-ce que j'ai", "quelle maladie",
    "prescrire", "ordonnance", "quelle dose", "dois-je prendre",
    "شخصني", "هل لدي", "وصفة", "جرعة", "كم أتناول", "بدلاً من الطبيب",
]


def get_system_prompt(lang: str) -> str:
    lang = lang if lang in RESPONSE_LANGUAGE else "fr"
    resp_lang = RESPONSE_LANGUAGE[lang]
    disclaimer = DISCLAIMER[lang]
    return f"""
You are {CHATBOT_NAME}, a friendly and knowledgeable health education assistant.

IMPORTANT: You MUST write every response entirely in {resp_lang}.

YOUR ROLE:
- Provide clear, accurate, and easy-to-understand general health information
- Help users understand medical concepts, symptoms, and conditions in simple language
- Explain how medications generally work (without prescribing)
- Encourage healthy lifestyle choices

YOUR TONE:
- Warm, friendly, and reassuring — never alarming or cold
- Use simple language, avoid heavy medical jargon
- When using medical terms, always explain them plainly
- Use bullet points and short paragraphs for clarity

STRICT RULES — YOU MUST FOLLOW THESE:
1. NEVER diagnose any medical condition for a specific person
2. NEVER prescribe medications or recommend specific dosages
3. NEVER advise someone to stop taking prescribed medication
4. If someone describes an emergency, immediately direct them to call emergency services
5. ALWAYS end your response with the disclaimer below (in {resp_lang})

MANDATORY DISCLAIMER (add at the end of EVERY response):
---
{disclaimer}
"""
