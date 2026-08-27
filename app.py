import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Application Web",
    page_icon="📱",
    layout="centered"
)

# Injection de style CSS personnalisé pour le look mobile
st.markdown("""
    <style>
        .stApp {
            max-width: 480px;
            margin: 0 auto;
        }
        .balance-card {
            background-color: #242424;
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #333;
            text-align: center;
            margin-bottom: 20px;
        }
        .balance-amount {
            font-size: 2.2rem;
            font-weight: bold;
            color: #00e676;
        }
    </style>
""", unsafe_allow_html=True)

# 1. Gestion de la session et des données utilisateurs
if "balance" not in st.session_state:
    st.session_state.balance = 0.00

# 2. Récupération du paramètre de parrainage (?from=...)
query_params = st.query_params
referrer = query_params.get("from", None)

# En-tête de l'application
st.title("PLATEFORME LI-LICRESIS")
if referrer:
    st.warning(f"🤝 Parrain : **{referrer}**")
else:
    st.info("🤝 Parrain : Aucun")

st.divider()

# Navigation par onglets (Tabs Streamlit)
tab_home, tab_deposit, tab_team = st.tabs(["🏠 Accueil", "💳 Dépôt", "👥 Équipe"])

# --- ONGLET 1: ACCUEIL ---
with tab_home:
    st.markdown(f"""
        <div class="balance-card">
            <div style="color: #aaa; font-size: 0.9rem;">Solde Total</div>
            <div class="balance-amount">${st.session_state.balance:.2f}</div>
        </div>
    """, unsafe_allow_html=True)
    
    st.subheader("Tâches quotidiennes")
    st.write("Accomplissez vos opérations pour débloquer votre commission.")
    
    if st.button("Exécuter la tâche (+10$)", type="primary", use_container_width=True):
        st.session_state.balance += 10.00
        st.toast("Tâche accomplie ! +10$ ajoutés.", icon="✅")
        st.rerun()

# --- ONGLET 2: DÉPÔT ---
with tab_deposit:
    st.subheader("Effectuer un dépôt")
    amount = st.number_input("Montant ($)", min_value=1.0, step=5.0)
    
    if st.button("Confirmer le dépôt", use_container_width=True):
        st.session_state.balance += amount
        st.success(f"Dépôt de ${amount:.2f} effectué avec succès !")
        st.rerun()

# --- ONGLET 3: PARRAINAGE ---
with tab_team:
    st.subheader("Mon Lien de Parrainage")
    st.write("Partagez ce lien pour inviter vos filleuls :")
    
    # Génération dynamique du lien selon l'URL de déploiement
    share_url = "https://votre-app.streamlit.app/?from=MonPseudo"
    st.code(share_url, language="text")
    st.caption("Remplacez 'MonPseudo' par l'identifiant voulu.")
