import streamlit as st
NEWS_DATA_API_KEY = st.secrets.get("NEWS_DATA_API_KEY")
GNEWS_API_KEY = st.secrets.get("GNEWS_API_KEY")
st.set_page_config(page_title="ESG Intelligence Dashboard", layout="wide")

if 'page' not in st.session_state:
    st.session_state.page = 'accueil'


def afficher_page_accueil():
    import streamlit as st
    import pandas as pd

    st.set_page_config(page_title="ESG Dashboard - Accueil", layout="wide", initial_sidebar_state="collapsed")

    # 🌿 Style CSS fonctionnel
    st.markdown("""
        <style>
        html, body, .stApp {
            padding: 0 !important;
            margin: 0 !important;
            height: 100% !important;
            overflow-x: hidden !important;
        }

    /* Écrase vraiment l'espace vertical Streamlit */
        .main .block-container {
            padding-top: 0 !important;
            margin-top: 0 !important;
            background: transparent !important;
        }
        /* SUPPRESSION TOTALE de TOUT ce qui est blanc */
        header[data-testid="stHeader"] {
            display: none !important;
            height: 0 !important;
            padding: 0 !important;
            margin: 0 !important;
        }

        .stApp {
            background: linear-gradient(135deg, #e8f5e8 0%, #f0fdf4 50%, #dcfce7 100%) !important;
        }


        /* MASQUER TOUS LES RECTANGLES BLANCS */
        .element-container, .stMarkdown, .stButton, 
        div[data-testid="stVerticalBlock"], 
        div[data-testid="column"] {
            background: transparent !important;
            padding: 0 !important;
            margin: 0 !important;
        }

        .stDeployButton, footer, #MainMenu {
            display: none !important;
        }

        /* TITRE SANS CADRE collé en haut */
        /* Réduction des espaces verticaux entre titre, expander et tableau */
        .subtitle {
            margin-bottom: -1rem !important;
            padding-bottom: 0rem !important;
        }

        div[data-testid="stExpander"] {
            margin-top: -3.5rem !important;
            margin-bottom: -3.5rem !important;
            padding-bottom: 0 !important;
        }
        .header-section {
            margin-top: -6rem !important;
            padding-top: 0 !important;
            padding-bottom: 1rem;
            text-align: center;
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }

        .main-title {
            font-size: 2.3rem;
            font-weight: 800;
            background: linear-gradient(135deg, #1b5e20, #2e7d32, #4caf50);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0 0 0.5rem 0;
        }

        .subtitle {
            font-size: 1.2rem;
            color: #2e7d32;
            font-weight: 500;
            margin: 0;
            margin-top: -0.5rem;
        }

        /* Layout principal SANS ESPACES */
        .content-section {
            display: flex;
            gap: 2rem;
            margin: -2rem 2rem 2rem 2rem;
        }

        .left-panel, .right-panel {
            background: transparent !important;
            padding: 2rem !important;
            border: none !important;
            box-shadow: none !important;
            backdrop-filter: none !important;
        }

        .left-panel {
            flex: 1;
            margin-bottom: -4rem !important;
            padding-bottom: 0 !important;
        }

        .right-panel {
            background: transparent !important;
            padding-top: 1rem !important;     /* ↑ ajoute un petit coussin au-dessus */
            margin-top: -4rem !important;     /* ↓ remonte davantage le panneau droit */
            padding-bottom: 0rem !important;
            border: none !important;
            box-shadow: none !important;
            backdrop-filter: none !important;
        }

        /* Texte intro */
        .intro-text {
            font-size: 16px;
            color: #2c3e2c;
            line-height: 1.8;
            margin-bottom: 2rem;
        }

        .intro-text strong {
            color: #1b5e20;
            font-weight: 600;
        }

        .feature-list {
            list-style: none;
            padding: 0;
            margin: 0;
        }

        .feature-list li {
            padding: 0.5rem 0;
            font-size: 15px;
            color: #2c3e2c;
        }

        /* Section titre */
        .section-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #1b5e20;
            margin-bottom: 1.5rem;
            margin-top: -3rem !important;  /* ← Remonte davantage le titre */
        }

        /* Tableau */
        .portfolio-table {
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
            margin-bottom: 1rem;
            margin-top: -1rem;
        }

        .portfolio-table table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }

        .portfolio-table th {
            background: linear-gradient(135deg, #4caf50, #66bb6a);
            color: white;
            padding: 12px 8px;
            text-align: left;
            font-weight: 600;
            font-size: 12px;
        }

        .portfolio-table td {
            padding: 5px 6px !important;  /* ← Réduction de la hauteur */
            border-bottom: 1px solid #f0f0f0;
            vertical-align: middle;
            font-size: 13px;
        }

        .portfolio-table tr:nth-child(even) {
            background-color: #f8fdf8;
        }

        .portfolio-table tr:hover {
            background-color: #e8f5e8;
            transition: background-color 0.2s ease;
        }

        /* Info box */
        .info-box {
            background: linear-gradient(135deg, rgba(33, 150, 243, 0.1), rgba(3, 169, 244, 0.05));
            border-left: 4px solid #2196f3;
            padding: 1rem;
            border-radius: 10px;
            font-size: 14px;
            color: #1565c0;
        }

        /* Bouton SANS ESPACES */
        .launch-section {
            text-align: center;
            padding: 1rem 0;
            margin: 0 2rem;
        }

        /* Style pour TOUS les boutons Streamlit */
        .stButton > button {
            background: linear-gradient(45deg, #00ff88, #00cc6a, #4caf50) !important;
            color: white !important;
            border: 2px solid #00ff88 !important;
            border-radius: 25px !important;
            font-size: 13px !important;
            font-weight: 700 !important;
            padding: 0.5rem 1.3rem !important;
            box-shadow: 
                0 0 20px rgba(0, 255, 136, 0.5),
                0 10px 30px rgba(76, 175, 80, 0.4) !important;
            transition: all 0.3s ease !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
            min-width: 150px !important;
            position: relative !important;
            overflow: hidden !important;
            animation: 
                rainbow-pulse 2.5s ease-in-out infinite,
                gentle-shake 2s ease-in-out infinite !important;
            cursor: pointer !important;
            text-shadow: 0 2px 4px rgba(0,0,0,0.2) !important;
        }

        .stButton > button:hover {
            transform: translateY(-4px) scale(1.05) !important;
            box-shadow: 
                0 0 30px rgba(0, 255, 136, 0.7),
                0 15px 40px rgba(76, 175, 80, 0.5) !important;
            animation: none !important;
        }

        /* Animation de changement de couleurs automatique */
        @keyframes rainbow-pulse {
            0% {
                background: linear-gradient(45deg, #00ff88, #00cc6a, #4caf50) !important;
                border-color: #00ff88 !important;
                box-shadow: 
                    0 0 20px rgba(0, 255, 136, 0.5),
                    0 10px 30px rgba(76, 175, 80, 0.4) !important;
            }
            25% {
                background: linear-gradient(45deg, #4caf50, #66bb6a, #81c784) !important;
                border-color: #4caf50 !important;
                box-shadow: 
                    0 0 25px rgba(76, 175, 80, 0.6),
                    0 12px 35px rgba(102, 187, 106, 0.5) !important;
            }
            50% {
                background: linear-gradient(45deg, #2196f3, #42a5f5, #64b5f6) !important;
                border-color: #2196f3 !important;
                box-shadow: 
                    0 0 30px rgba(33, 150, 243, 0.7),
                    0 15px 40px rgba(66, 165, 245, 0.6) !important;
            }
            75% {
                background: linear-gradient(45deg, #ff9800, #ffb74d, #ffcc02) !important;
                border-color: #ff9800 !important;
                box-shadow: 
                    0 0 25px rgba(255, 152, 0, 0.6),
                    0 12px 35px rgba(255, 183, 77, 0.5) !important;
            }
            100% {
                background: linear-gradient(45deg, #00ff88, #00cc6a, #4caf50) !important;
                border-color: #00ff88 !important;
                box-shadow: 
                    0 0 20px rgba(0, 255, 136, 0.5),
                    0 10px 30px rgba(76, 175, 80, 0.4) !important;
            }
        }

        /* Animation de secousse légère pour attirer l'attention */
        @keyframes gentle-shake {
            0%, 95% { 
                transform: translateX(0) scale(1); 
            }
            96% { 
                transform: translateX(-2px) scale(1.01); 
            }
            97% { 
                transform: translateX(2px) scale(1.01); 
            }
            98% { 
                transform: translateX(-1px) scale(1.01); 
            }
            99% { 
                transform: translateX(1px) scale(1.01); 
            }
        }

        /* Responsive */
        @media (max-width: 1200px) {
            .content-section {
                flex-direction: column;
            }
            .main-title {
                font-size: 2.2rem;
            }
        }
        .intro-text {
            margin-top: -6rem !important;  /* ← Réduit l'espace vertical au-dessus du texte */
        }

        /* Classe pour masquer le contenu principal */
        .hidden-content {
            display: none !important;
        }
        
        /* Bouton retour à l'accueil amélioré */
        #go_back_final button {
            background: linear-gradient(135deg, #388e3c, #4caf50) !important;
            color: white !important;
            font-weight: 500 !important;
            border: none !important;
            border-radius: 20px !important;
            padding: 0.4rem 1rem !important;        /* Plus petit padding */
            font-size: 12px !important;             /* Taille de police réduite */
            box-shadow: 0 3px 12px rgba(76, 175, 80, 0.25) !important;
            transition: all 0.25s ease-in-out !important;
            margin-top: -2.5rem !important;         /* Remonté plus haut */
            margin-bottom: 1rem !important;
            min-width: 100px !important;            /* Largeur minimale contrôlée */
            height: 32px !important;                /* Hauteur fixe plus petite */
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            text-transform: none !important;        /* Pas de majuscules */
            letter-spacing: 0.3px !important;      /* Espacement léger */
        }

        #go_back_final button:hover {
            transform: translateY(-1.5px) scale(1.01) !important;  /* Animation plus subtile */
            box-shadow: 0 5px 18px rgba(76, 175, 80, 0.35) !important;
            background: linear-gradient(135deg, #2e7d32, #388e3c) !important;  /* Couleur plus foncée au hover */
        }

        #go_back_final button:active {
            transform: translateY(0px) scale(0.98) !important;     /* Effet de clic */
            box-shadow: 0 2px 8px rgba(76, 175, 80, 0.2) !important;
        }

        /* Container du bouton pour un meilleur positionnement */
        #go_back_final {
            display: flex !important;
            justify-content: flex-end !important;
            margin-top: -1rem !important;
            padding-right: 0.5rem !important;


        </style>
            """, unsafe_allow_html=True)

    # Initialiser le state pour contrôler l'affichage
    if 'show_details' not in st.session_state:
        st.session_state.show_details = False

    # Header
    st.markdown('''
    <div class="header-section">
        <div class="main-title">🌿 ESG Intelligence Dashboard</div>
        <div class="subtitle">Surveillance intelligente des enjeux Environnementaux, Sociaux et de Gouvernance</div>
    </div>
    ''', unsafe_allow_html=True)

    # Espacement avant le bouton
    st.markdown('<div style="margin-top: 1rem;"></div>', unsafe_allow_html=True)

    # Bouton pour basculer l'affichage des détails
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📘 En savoir plus sur le fonctionnement du modèle" if not st.session_state.show_details else "🔙 Retour au tableau de bord", 
                     use_container_width=True):
            st.session_state.show_details = not st.session_state.show_details
            st.rerun()

    # Afficher les détails du modèle si demandé
    if st.session_state.show_details:
        # Section contenu pour les détails
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        st.markdown('<div class="left-panel">', unsafe_allow_html=True)
        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown('''
            <div style="
                background: #e8f5e9;
                border-left: 4px solid #4caf50;
                border-radius: 12px;
                padding: 1.3rem;
                margin-top: 1rem;
                font-family: 'Segoe UI', sans-serif;
                color: #2c3e2c;
                font-size: 15px;
                line-height: 1.6;
                box-shadow: 0 2px 12px rgba(0,0,0,0.03);
            ">

            <p style="margin-bottom: 1.2rem;">
            <div style="background: #d8f3dc; border-left: 6px solid #43a047; padding: 1rem; border-radius: 10px; margin-bottom: 1.5rem; box-shadow: 0 1px 4px rgba(0,0,0,0.05); display: flex; align-items: center;">
            <div style="font-size: 1.5rem; margin-right: 10px;">💡</div>
            <div style="font-size: 16px; line-height: 1.5; color: #1b4332;">
                <strong>En combinant <span style="color:#2e7d32;">NLP</span>, <span style="color:#2e7d32;">multilinguisme</span> et <span style="color:#2e7d32;">agrégation multi-sources</span></strong>, notre modèle offre une vision stratégique et une veille réactive pour analyser les controverses et enjeux ESG.
            </div>
            </div>

            <h4 style="color: #1b5e20; margin-bottom: 1rem;">📘 Étapes clés du fonctionnement :</h4>

            <div style="display: flex; flex-direction: column; gap: 0.6rem;">

            <div style="background: #d8f3dc; border-radius: 8px; padding: 0.45rem 0.7rem;
                        display: flex; align-items: center; box-shadow: 0 1px 2px rgba(0,0,0,0.02); line-height: 1.4">
                <div style="font-size: 18px; margin-right: 10px;">🧭</div>
                <div><strong>Sélection indicative de 7 entreprises</strong> exposées aux <strong>risques</strong> ESG et médiatiquement visibles</div>
            </div>

            <div style="background: #d8f3dc; border-radius: 8px; padding: 0.45rem 0.7rem;
                        display: flex; align-items: center; box-shadow: 0 1px 2px rgba(0,0,0,0.02); line-height: 1.4">
                <div style="font-size: 18px; margin-right: 10px;">🌍</div>
                <div><strong>Collecte d'actualités</strong> : via sources fiables (NewsData, Google RSS, GNews), en <strong>français</strong> et <strong>anglais</strong></div>
            </div>

            <div style="background: #d8f3dc; border-radius: 8px; padding: 0.45rem 0.7rem;
                        display: flex; align-items: center; box-shadow: 0 1px 2px rgba(0,0,0,0.02); line-height: 1.4">
                <div style="font-size: 18px; margin-right: 10px;">🧠</div>
                <div><strong>Traitement NLP</strong> : nettoyage des textes, vectorisation et recherche de similarité sémantique</div>
            </div>

            <div style="background: #d8f3dc; border-radius: 8px; padding: 0.45rem 0.7rem;
                        display: flex; align-items: center; box-shadow: 0 1px 2px rgba(0,0,0,0.02); line-height: 1.4">
                <div style="font-size: 18px; margin-right: 10px;">🧾</div>
                <div><strong>Filtrage ESG intelligent</strong> : détection des articles contenant des <strong>mots-clés ESG multilingues</strong></div>
            </div>

            <div style="background: #d8f3dc; border-radius: 8px; padding: 0.45rem 0.7rem;
                        display: flex; align-items: center; box-shadow: 0 1px 2px rgba(0,0,0,0.02); line-height: 1.4">
                <div style="font-size: 18px; margin-right: 10px;">✨</div>
                <div><strong>Sélection des articles</strong> : suppression des doublons et sélection des <strong>contenus les plus pertinents</strong></div>
            </div>

            <div style="background: #d8f3dc; border-radius: 8px; padding: 0.45rem 0.7rem;
                        display: flex; align-items: center; box-shadow: 0 1px 2px rgba(0,0,0,0.02); line-height: 1.4">
                <div style="font-size: 18px; margin-right: 10px;">📊</div>
                <div><strong>Restitution claire</strong> : affichage par entreprise, mots-clés détectés, résumé & lien source</div>
            </div>

            </div>
            </div>
            ''', unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div style="display: flex; justify-content: center; align-items: center; height: 100%;">
            <img src="https://i.postimg.cc/W391ZHmn/shema.png"
                alt="Schéma ESG"
                style="
                    height: 550px;
                    border-radius: 10px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                    background-color: #e8f5e9;
                    padding: 10px;
                    object-fit: contain;
                ">
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        # Afficher le contenu principal seulement si on n'est pas en mode détails
        # Section contenu
        st.markdown('<div class="content-section">', unsafe_allow_html=True)
        st.markdown('<div class="left-panel">', unsafe_allow_html=True)
        # Panel droit
        st.markdown('<div class="right-panel">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📌 Portefeuille Analysé</div>', unsafe_allow_html=True)

        # Tableau
        portfolio_html = '''
        <div class="portfolio-table">
            <table>
                <thead>
                    <tr>
                        <th>🏢 Entreprise</th>
                        <th>📈 Ticker</th>
                        <th>🌍 Pays</th>
                        <th>🏭 Secteur</th>
                        <th>🎯 Focus ESG</th>
                    </tr>
                </thead>
                <tbody>
                    <tr><td><strong>Apple</strong></td><td>AAPL</td><td>USA</td><td>Tech</td><td>Chaîne d'approvisionnement & droits humains</td></tr>
                    <tr><td><strong>Renault</strong></td><td>RNO.PA</td><td>France</td><td>Auto</td><td>Transition électrique & restructurations</td></tr>
                    <tr><td><strong>Pfizer</strong></td><td>PFE</td><td>USA</td><td>Santé</td><td>Éthique médicale & accès aux soins</td></tr>
                    <tr><td><strong>Nestlé</strong></td><td>NESN.SW</td><td>Suisse</td><td>Conso</td><td>Controverses eau & nutrition infantile</td></tr>
                    <tr><td><strong>TotalEnergies</strong></td><td>TTE.PA</td><td>France</td><td>Énergie</td><td>Transition climat & greenwashing</td></tr>
                    <tr><td><strong>Alstom</strong></td><td>ALO.PA</td><td>France</td><td>Transport</td><td>Innovation verte & gouvernance</td></tr>
                    <tr><td><strong>Tesco</strong></td><td>TSCO.L</td><td>UK</td><td>Distribution</td><td>Impact social & pratiques durables</td></tr>
                </tbody>
            </table>
        </div>
        '''

        st.markdown(portfolio_html, unsafe_allow_html=True)
        # Centrage du bouton "DÉMARRER L'ANALYSE ESG"
        left, center, right = st.columns([2, 1.3, 2])

        with center:
            if st.button("🚀 DÉMARRER L'ANALYSE ESG", key="go_to_bloc2"):
                st.session_state.page = 'analyse'
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)
       
    # 👣 FOOTER
    st.markdown("""
    <div style="text-align: center; font-weight: bold; font-size: 14px; margin-top: -1.5rem;">
        👨‍💻 Développé par Khemais Jelidi | Projet ESG Intelligence - 2025 🛰️
    </div>
    """, unsafe_allow_html=True)

def afficher_page_analyse():
    import streamlit as st
    import feedparser
    import requests
    from datetime import datetime, timedelta
    import re
    import difflib

    # 🔑 Mots-clés ESG enrichis
    esg_keywords = {
        "Environnement": [
            "pollution", "déchet", "recyclage", "émission", "carbone", "biodiversité",
            "durabilité", "écologie", "déforestation", "gaz à effet de serre", "climat",
            "transition énergétique", "greenwashing", "énergie renouvelable", "nucléaire", "solaire", "éolien",
            "polluting", "waste", "recycling", "emission", "carbon", "biodiversity",
            "sustainability", "ecology", "deforestation", "greenhouse gas", "climate",
            "energy transition", "renewable energy", "greenwashing", "nuclear", "solar", "wind"
        ],
        "Social": [
            "diversité", "égalité", "inclusion", "harcèlement", "discrimination", "travail des enfants",
            "droit humain", "conditions de travail", "syndicat", "santé mentale", "accident du travail",
            "égalité salariale", "sécurité", "conditions sociales", "licenciement",
            "diversity", "equality", "inclusion", "harassment", "discrimination", "child labor",
            "human right", "working condition", "union", "mental health", "work accident",
            "equal pay", "safety", "social conditions", "layoff"
        ],
        "Gouvernance": [
            "corruption", "fraude", "conflit d'intérêt", "audit", "transparence", "gouvernance",
            "compliance", "éthique", "conseil d'administration", "rémunération des dirigeants",
            "blanchiment", "whistleblower", "sanction", "procès", "amende",
            "corruption", "fraud", "conflict of interest", "audit", "transparency", "governance",
            "compliance", "ethics", "board of directors", "executive pay",
            "money laundering", "whistleblower", "trial", "fine", "lawsuit"
        ]
    }
            
    # ✨ Fonctions inchangées
    def normalize_text(text):
        text = re.sub(r'\s+', ' ', text.lower()).strip()
        return re.sub(r'[^\w\s]', '', text)

    def remove_redundant_articles(articles):
        seen = set()
        unique_articles = []
        for article in articles:
            norm_title = normalize_text(article["title"])
            if all(difflib.SequenceMatcher(None, norm_title, s).ratio() < 0.85 for s in seen):
                seen.add(norm_title)
                unique_articles.append(article)
        return unique_articles

    def fetch_rss_articles(company):
        articles = []
        query = f"{company} after:{(datetime.now() - timedelta(days=180)).strftime('%Y-%m-%d')}"
        query = query.replace(" ", "+")
        rss_sources = [("Google RSS (FR)", "fr", "FR", "FR:fr"), ("Google RSS (EN)", "en", "US", "US:en")]
        for label, hl, gl, ceid in rss_sources:
            url = f"https://news.google.com/rss/search?q={query}&hl={hl}&gl={gl}&ceid={ceid}"
            feed = feedparser.parse(url)
            for entry in feed.entries:
                articles.append({
                    "title": entry.title,
                    "link": entry.link,
                    "published": entry.get("published", ""),
                    "source": label,
                    "lang": hl
                })
        return articles

    def fetch_newsdata_articles(company):
        api_key = NEWS_DATA_API_KEY
        results = []
        for lang in ["fr", "en"]:
            url = f"https://newsdata.io/api/1/news?apikey={api_key}&q={company}&language={lang}"
            response = requests.get(url)
            if response.status_code == 200:
                for a in response.json().get("results", []):
                    results.append({
                        "title": a.get("title", ""),
                        "link": a.get("link", ""),
                        "published": a.get("pubDate", ""),
                        "source": f"NewsData.io ({lang.upper()})",
                        "lang": lang
                    })
        return results

    def fetch_gnews_articles(company):
        api_key = GNEWS_API_KEY
        results = []
        for lang in ["fr", "en"]:
            url = f"https://gnews.io/api/v4/search?q={company}&lang={lang}&max=10&token={api_key}"
            response = requests.get(url)
            if response.status_code == 200:
                for a in response.json().get("articles", []):
                    results.append({
                        "title": a.get("title", ""),
                        "link": a.get("url", ""),
                        "published": a.get("publishedAt", ""),
                        "source": f"GNews ({lang.upper()})",
                        "lang": lang
                    })
        return results

    def detect_esg_keywords(text):
        found = set()
        norm = normalize_text(text)
        for keywords in esg_keywords.values():
            for kw in keywords:
                if kw.lower() in norm:
                    found.add(kw.lower())
        return list(found)

    company_exact_names = {
        "Apple": "Apple",
        "Renault": "Renault",
        "Pfizer": "Pfizer",
        "Nestlé": "Nestlé",
        "Total": "TotalEnergies",
        "Alstom": "Alstom",
        "Tesco": "Tesco"
    }

    def get_esg_articles(company):
        all_articles = (
            fetch_newsdata_articles(company)
            + fetch_rss_articles(company)
            + fetch_gnews_articles(company)
        )

        # 🧠 Nom exact à chercher (ex: Total => TotalEnergies)
        exact_name = company_exact_names.get(company, company)

        # 🧼 Ne conserver que les titres contenant le nom exact
        all_articles = [a for a in all_articles if exact_name.lower() in a["title"].lower()]

        # 🔁 Suppression des doublons
        all_articles = remove_redundant_articles(all_articles)

        # 🔍 Analyse ESG
        esg_articles, non_esg_articles = [], []
        for article in all_articles:
            keywords = detect_esg_keywords(article["title"])
            article["keywords"] = keywords
            if keywords:
                esg_articles.append(article)
            else:
                non_esg_articles.append(article)

        return esg_articles, non_esg_articles, all_articles

    # 🌿 STYLE CSS AMÉLIORÉ
    st.set_page_config(page_title="🌿 ESG Intelligence Dashboard", layout="wide")
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

        html, body, .stApp {
            font-family: 'Poppins', sans-serif;
            background: linear-gradient(135deg, #e8f5e8 0%, #f0fdf4 100%);
            color: #1a5a1a;
        }
        div.stButton > button {
            background: linear-gradient(45deg, #00ff88, #00cc6a, #4caf50) !important;
            color: white !important;
            border: 2px solid #00ff88 !important;
            border-radius: 25px !important;
            font-size: 13px !important;
            font-weight: 700 !important;
            padding: 0.6rem 1.8rem !important;
            box-shadow: 
                0 0 20px rgba(0, 255, 136, 0.5),
                0 10px 30px rgba(76, 175, 80, 0.4) !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
            white-space: nowrap !important;
            cursor: pointer !important;
            text-shadow: 0 2px 4px rgba(0,0,0,0.2) !important;
            animation: 
                rainbow-pulse 2.5s ease-in-out infinite,
                gentle-shake 2s ease-in-out infinite !important;
        }

        div.stButton > button:hover {
            transform: translateY(-4px) scale(1.05) !important;
            box-shadow: 
                0 0 30px rgba(0, 255, 136, 0.7),
                0 15px 40px rgba(76, 175, 80, 0.5) !important;
            animation: none !important;
        }

        @keyframes rainbow-pulse {
            0%   { background: linear-gradient(45deg, #00ff88, #00cc6a, #4caf50); }
            25%  { background: linear-gradient(45deg, #4caf50, #66bb6a, #81c784); }
            50%  { background: linear-gradient(45deg, #2196f3, #42a5f5, #64b5f6); }
            75%  { background: linear-gradient(45deg, #ff9800, #ffb74d, #ffcc02); }
            100% { background: linear-gradient(45deg, #00ff88, #00cc6a, #4caf50); }
        }

        @keyframes gentle-shake {
            0%, 95% { transform: translateX(0) scale(1); }
            96%     { transform: translateX(-2px) scale(1.01); }
            97%     { transform: translateX(2px) scale(1.01); }
            98%     { transform: translateX(-1px) scale(1.01); }
            99%     { transform: translateX(1px) scale(1.01); }
        }

        header[data-testid="stHeader"] {
            display: none;
        }

        .block-container {
            padding-top: 0.3rem !important;
            padding-bottom: 0.3rem !important;
            max-width: 1200px;
        }

        /* Titre principal avec gradient */
        .main-title {
            background: linear-gradient(135deg, #2d7d32, #4caf50);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-size: 2rem;
            font-weight: 700;
            text-align: center;
            margin-bottom: 0.3rem;
        }

        /* Section d'accueil stylée */
        .welcome-section {
            background: white;
            padding: 0.8rem;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(76, 175, 80, 0.1);
            margin-bottom: 0.5rem;
            border: 1px solid rgba(76, 175, 80, 0.2);
        }

        /* Sidebar améliorée */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ffffff 0%, #f8fffe 100%);
            border-right: 3px solid #4caf50;
        }

        /* Tags multiselect en vert */
        .stMultiSelect > div > div > div > div {
            background-color: #e8f5e9 !important;
            border: 2px solid #4caf50 !important;
        }

        /* Tags sélectionnés en vert */
        .stMultiSelect > div > div > div > div > div {
            background-color: #4caf50 !important;
            color: white !important;
            border-radius: 15px !important;
            font-weight: 500 !important;
        }

        /* Correction spécifique pour les tags avec croix */
        .stMultiSelect span[data-baseweb="tag"] {
            background-color: #4caf50 !important;
            color: white !important;
            border: none !important;
        }

        /* Icône de suppression dans les tags */
        .stMultiSelect span[data-baseweb="tag"] svg {
            fill: white !important;
        }

        /* Radio buttons en vert */
        .stRadio > div {
            background-color: #f1f8e9;
            padding: 1rem;
            border-radius: 10px;
            border: 1px solid #c8e6c9;
        }

        .stRadio > div > label > div:first-child {
            background-color: white !important;
            border: 2px solid #4caf50 !important;
        }

        .stRadio > div > label > div:first-child > div {
            background-color: #4caf50 !important;
        }

        /* Checkbox en vert */
        .stCheckbox > label > div:first-child {
            background-color: white !important;
            border: 2px solid #4caf50 !important;
        }

        .stCheckbox > label > div:first-child > div {
            background-color: #4caf50 !important;
        }

        /* Correction pour la checkbox cochée */
        .stCheckbox input:checked + div {
            background-color: #4caf50 !important;
            border-color: #4caf50 !important;
        }

        /* Icône de la checkbox */
        .stCheckbox input:checked + div svg {
            fill: white !important;
        }

        /* Bouton principal stylé */
        .stButton > button {
            background: linear-gradient(135deg, #4caf50, #66bb6a) !important;
            color: white !important;
            border: none !important;
            border-radius: 25px !important;
            font-size: 18px !important;
            font-weight: 600 !important;
            padding: 0.8rem 2rem !important;
            box-shadow: 0 8px 25px rgba(76, 175, 80, 0.3) !important;
            transition: all 0.3s ease !important;
            text-transform: uppercase !important;
            letter-spacing: 1px !important;
        }

        .stButton > button:hover {
            transform: translateY(-3px) !important;
            box-shadow: 0 12px 35px rgba(76, 175, 80, 0.4) !important;
        }

        /* Cards d'articles améliorées */
        .esg-card {
            background: linear-gradient(135deg, #ffffff 0%, #fafffe 100%);
            padding: 1rem;
            border-left: 4px solid #4CAF50;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.06);
            margin-bottom: 1rem;
            transition: all 0.3s ease;
            border: 1px solid rgba(76, 175, 80, 0.1);
        }

        .esg-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }

        /* Titres d'entreprise */
        .company-title {
            background: linear-gradient(135deg, #2e7d32, #4caf50);
            color: white;
            padding: 0.6rem 1rem;
            margin: 1rem 0 0.5rem 0;
            border-radius: 15px;
            font-size: 1.2rem;
            font-weight: 600;
            text-align: center;
            box-shadow: 0 5px 20px rgba(76, 175, 80, 0.3);
        }

        /* Tags de mots-clés améliorés */
        .keyword-tag {
            background: linear-gradient(135deg, #c8e6c9, #a5d6a7);
            color: #1b5e20;
            padding: 4px 12px;
            border-radius: 20px;
            margin: 2px;
            font-size: 12px;
            font-weight: 500;
            display: inline-block;
            border: 1px solid #81c784;
            box-shadow: 0 2px 8px rgba(76, 175, 80, 0.2);
        }

        /* Liens stylés */
        .article-link {
            background: linear-gradient(135deg, #388e3c, #4caf50);
            color: white !important;
            padding: 8px 16px;
            border-radius: 20px;
            text-decoration: none !important;
            font-size: 13px;
            font-weight: 500;
            display: inline-block;
            margin-top: 10px;
            transition: all 0.3s ease;
            box-shadow: 0 3px 10px rgba(76, 175, 80, 0.3);
        }

        .article-link:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(76, 175, 80, 0.4);
        }

        /* Footer stylé */
        .footer {
            background: linear-gradient(135deg, #2e7d32, #4caf50);
            color: white;
            text-align: center;
            padding: 2rem;
            margin-top: 3rem;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(76, 175, 80, 0.3);
        }

        /* Spinner personnalisé */
        .stSpinner > div {
            border-top-color: #4caf50 !important;
        }

        /* Styles supplémentaires pour forcer le vert */
        [data-baseweb="tag"] {
            background-color: #4caf50 !important;
            color: white !important;
        }

        /* Override pour tous les éléments rouges par défaut */
        .st-emotion-cache-1gulkj5,
        .st-emotion-cache-5uatcg {
            background-color: #4caf50 !important;
        }
        /* ✅ Forcer "🌿 ESG uniquement" sur une seule ligne et le décaler */

        .stCheckbox {
            white-space: nowrap !important;
            display: flex !important;
            align-items: flex-start !important;
            gap: 6px !important;
            margin-left: -20px !important;    /* 🔁 plus proche de "Langue" */
            margin-top: 6px !important;       /* 🔁 un peu plus bas */
        }
        .stCheckbox > label * {
            color: white !important;
        }

        .stCheckbox > label {
            font-size: 14px !important;
            font-weight: 500 !important;
            color: white !important;
            background-color: #4caf50 !important;
            padding: 4px 10px;
            border-radius: 8px;
            line-height: 1.4;
        }
        
        /* Bouton retour à l'accueil amélioré */
        .retour-bouton-container {
            position: fixed;
            bottom: 100px;
            right: 185px;
            z-index: 9999;
        }

        .retour-bouton-container button {
            background-color: #e6f4ea;
            color: #006400;
            border: 1px solid #a9d7b0;
            padding: 0.5rem 1rem;
            font-size: 14px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s ease-in-out;
        }

        .retour-bouton-container button:hover {
            background-color: #cde9d8;
        }
        </style>

        <div class="retour-bouton-container">
            <form action="?retour=1" method="get">
                <button type="submit">⬅️ Retour à l’accueil</button>
            </form>
        </div>
        
        """,unsafe_allow_html=True)

    # 🎯 Redirection manuelle si le bouton a été cliqué
    if st.query_params.get("retour") == ["1"]:
        st.session_state.page = "accueil"
        st.query_params.clear()  # Nettoie l’URL
        st.rerun()
    

    # 🏠 PAGE D'ACCUEIL
    st.markdown("""
    <h1 style='font-size: 1.8rem; color: #1b5e20; font-weight: 700;'>
        🌿 ESG Intelligence Dashboard
    </h1>
    """, unsafe_allow_html=True)

    # Créer des colonnes pour la présentation
    st.markdown("""
    **L’actualité ESG** d’un portefeuille de valeurs exemple, **automatiquement analysée par notre IA** – adaptable à toutes les entreprises de votre choix.
    """)

    # Étapes en colonnes
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="background: #e8f5e9; padding: 0.4rem; border-radius: 8px; text-align: center; border: 1px solid #4caf50; font-size: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 0.4rem;">🏢</div>
            <strong style="color: #2e7d32; font-size: 15px;">1. Sélectionnez</strong><br>
            <span style="color: #555; font-size: 13px;">les entreprises</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="background: #e8f5e9; padding: 0.4rem; border-radius: 8px; text-align: center; border: 1px solid #4caf50; font-size: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 0.4rem;">🎯</div>
            <strong style="color: #2e7d32; font-size: 15px;">2. Choisissez</strong><br>
            <span style="color: #555; font-size: 13px;">vos filtres</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style="background: #e8f5e9; padding: 0.4rem; border-radius: 8px; text-align: center; border: 1px solid #4caf50; font-size: 12px;">
            <div style="font-size: 1.8rem; margin-bottom: 0.4rem;">🚀</div>
            <strong style="color: #2e7d32; font-size: 15px;">3. Lancez</strong><br>
            <span style="color: #555; font-size: 13px;">l'analyse</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

    # 🎯 SÉLECTION UTILISATEUR
    st.markdown("### 🎛️ Configuration")

    col1, col2 = st.columns([2, 1])

    with col1:
        companies = ["Apple", "Renault", "Pfizer", "Nestlé", "Total", "Alstom", "Tesco"]
        selected_companies = st.multiselect(
            "🏢 **Entreprises à analyser**", 
            companies,
            help="Sélectionnez une ou plusieurs entreprises",
            placeholder="Sélectionnez une ou plusieurs entreprises"
        )

    with col2:
        subcol1, subcol2 = st.columns([1, 1])

        with subcol1:
            lang_filter = st.radio(
                "🌐 **Langue**", 
                ["FR", "EN", "FR + EN"], 
                index=2,
                help="Langue des articles"
            )

    with subcol2:
        st.markdown("<div style='margin-top: 0.5rem'></div>", unsafe_allow_html=True)
        esg_only = st.checkbox(
            "🌿 **ESG uniquement**", 
            True,
            help="Articles ESG seulement"
        )
        
    st.markdown("""
        <style>
        .stButton {
            margin-top: -40px !important;
            margin-bottom: 10px !important;
        }
        

</style>
    """, unsafe_allow_html=True)
    if st.button("🚀 Lancer l'analyse ESG"):
        if not selected_companies:
            st.warning("❗ Veuillez sélectionner au moins une entreprise.")
            st.stop()

        for company in selected_companies:
            with st.spinner(f"🔄 Analyse des articles ESG pour {company}..."):
                esg, non_esg, all_ = get_esg_articles(company)

            articles = esg if esg_only else all_

            # Titre de l'entreprise avec style simple mais efficace
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #2e7d32, #4caf50); color: white; padding: 0.8rem 1rem; 
                        margin: 1rem 0 0.8rem 0; border-radius: 10px; text-align: center; 
                        box-shadow: 0 3px 10px rgba(76, 175, 80, 0.3);">
                <h3 style="margin: 0; font-size: 1.2rem;">📌 {company} — {len(articles)} article(s)</h3>
            </div>
            """, unsafe_allow_html=True)

            if not articles:
                st.info(f"Aucun article trouvé pour {company} avec les critères sélectionnés.")
                continue

            for article in articles:
                if lang_filter != "FR + EN" and article["lang"].upper() != lang_filter:
                    continue

                # Badges ESG avec couleurs
                badge = ""
                if any(k in article["keywords"] for k in esg_keywords["Environnement"]):
                    badge = "🌿"
                elif any(k in article["keywords"] for k in esg_keywords["Social"]):
                    badge = "🤝"
                elif any(k in article["keywords"] for k in esg_keywords["Gouvernance"]):
                    badge = "⚖️"

                keywords_html = "".join([
                    f'<span class="keyword-tag">{kw}</span>'
                    for kw in article["keywords"]
                ])

                st.markdown(f"""
                <div class="esg-card">
                    <h4 style="margin-bottom:0.5rem; font-size: 1.1rem; color: #2e7d32; font-weight: 600;">
                        {badge} {article["title"]}
                    </h4>
                    <div style="display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 0.8rem; font-size: 12px; color: #555;">
                        <span>📰 <strong>{article['source']}</strong></span>
                        <span>🗓 {article['published']}</span>
                        <span>🌐 <strong>{article['lang'].upper()}</strong></span>
                    </div>
                    <div style="margin-bottom: 0.8rem;">
                        <strong style="color: #2e7d32; font-size: 13px;">🧠 Mots-clés :</strong><br>
                        {keywords_html if keywords_html else '<em style="color: #666; font-size: 12px;">Aucun mot-clé ESG</em>'}
                    </div>
                    <a href="{article['link']}" target="_blank" class="article-link">
                        📖 Lire l'article
                    </a>
                </div>
                """, unsafe_allow_html=True)

    # 👣 FOOTER
    st.markdown("""
    <div style="text-align: center; font-weight: bold; font-size: 14px; margin-top: 4rem;">
        👨‍💻 Développé par Khemais Jelidi | Projet ESG Intelligence - 2025 🛰️
    </div>
    """, unsafe_allow_html=True)

if st.session_state.page == 'accueil':
    afficher_page_accueil()
elif st.session_state.page == 'analyse':
    afficher_page_analyse()



