import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="Profilage des joueurs", layout="wide")


@st.cache_data
def charger():
    joueurs = pd.read_csv("data/joueurs_resultats.csv")
    joueurs["nom"] = joueurs["short_name"] + " | " + joueurs["club_name"]
    joueurs["valeur_millions"] = joueurs["value_eur"] / 1e6
    return joueurs


@st.cache_data
def normaliser(joueurs, attributs):
    return pd.DataFrame(StandardScaler().fit_transform(joueurs[attributs]), index=joueurs.index)


joueurs = charger()
familles = ("attacking_", "skill_", "movement_", "power_", "mentality_", "defending_", "goalkeeping_")
attributs = [c for c in joueurs.columns if c.startswith(familles)]
X = normaliser(joueurs, attributs)
colonnes_vues = ["short_name", "club_name", "league_name", "age", "poste", "profil", "overall", "valeur_millions"]

st.title("Profilage des joueurs de football")
st.caption("Données FIFA 21. Groupe 6 : Ourred Islem Charaf Eddine, Abdellah Es Souaidi, Chemseddine A Guerinik, Abdelbasset Dehmani, Mohamed El Mehdi Marhfour")

st.sidebar.header("Filtres")
liste_postes = sorted(joueurs["poste"].unique())
postes = st.sidebar.multiselect("Poste", liste_postes, default=liste_postes)
championnats = st.sidebar.multiselect("Championnat (vide = tous)", sorted(joueurs["league_name"].unique()))
age_bas, age_haut = int(joueurs["age"].min()), int(joueurs["age"].max())
age_min, age_max = st.sidebar.slider("Âge", age_bas, age_haut, (age_bas, age_haut))
budget = st.sidebar.slider("Budget maximum (millions d'euros)", 0.0, 106.0, 106.0, 0.5)

filtre = joueurs[
    joueurs["poste"].isin(postes)
    & joueurs["age"].between(age_min, age_max)
    & (joueurs["valeur_millions"] <= budget)
]
if championnats:
    filtre = filtre[filtre["league_name"].isin(championnats)]
st.sidebar.metric("Joueurs sélectionnés", len(filtre))

onglet1, onglet2, onglet3 = st.tabs(["Projection ACP", "Joueurs similaires", "Profils et postes"])

with onglet1:
    st.write("Chaque point est un joueur placé sur les deux premiers axes de l'ACP. La couleur montre son profil.")
    fig = px.scatter(filtre, x="pc1", y="pc2", color="profil", hover_name="short_name",
                     hover_data=["club_name", "poste", "overall", "valeur_millions"], opacity=0.6, height=650)
    st.plotly_chart(fig, width="stretch")

with onglet2:
    st.write("Choisissez un joueur. On cherche les 10 joueurs les plus proches dans les filtres choisis, par exemple avec un budget plus petit.")
    noms = joueurs.sort_values("overall", ascending=False)["nom"]
    nom = st.selectbox("Joueur", noms)
    choisi = joueurs.index[joueurs["nom"] == nom][0]
    st.dataframe(joueurs.loc[[choisi], colonnes_vues], hide_index=True)

    distances = ((X.loc[filtre.index] - X.loc[choisi]) ** 2).sum(axis=1) ** 0.5
    voisins = filtre.assign(distance=distances.round(2)).drop(choisi, errors="ignore").nsmallest(10, "distance")
    st.subheader("Les 10 joueurs les plus proches")
    st.dataframe(voisins[colonnes_vues + ["distance"]], hide_index=True)

    st.subheader("Les voisins sur la projection ACP")
    st.write("Le nuage gris montre tous les joueurs filtrés. Les voisins sont en vert et le joueur choisi est l'étoile rouge. "
             "Les distances sont calculées sur les 33 attributs, donc certains voisins peuvent paraître un peu plus loin sur ce plan à deux axes.")
    choisi_seul = joueurs.loc[[choisi]]
    fig = px.scatter(filtre, x="pc1", y="pc2", hover_name="short_name", hover_data=["club_name", "poste", "overall", "valeur_millions"],
                     opacity=0.35, color_discrete_sequence=["lightgrey"], height=650,
                     labels={"pc1": "Axe 1 de l'ACP", "pc2": "Axe 2 de l'ACP"})
    fig.data[0].update(name="Joueurs filtrés", showlegend=True)
    fig.add_scatter(x=voisins["pc1"], y=voisins["pc2"], mode="markers", hovertext=voisins["short_name"], hoverinfo="text",
                    marker=dict(size=12, color="#1F8A5B", line=dict(width=1, color="white")), name="Voisins")
    fig.add_scatter(x=choisi_seul["pc1"], y=choisi_seul["pc2"], mode="markers+text", text=choisi_seul["short_name"], textposition="top center",
                    marker=dict(size=20, color="#C0563F", symbol="star", line=dict(width=1, color="white")), name="Joueur choisi")
    st.plotly_chart(fig, width="stretch")

with onglet3:
    st.write("Comparaison entre les profils trouvés par KMeans et le poste officiel des joueurs.")
    st.dataframe(pd.crosstab(filtre["profil"], filtre["poste"]))
    fig = px.histogram(filtre, x="profil", color="poste", barmode="group", height=450)
    st.plotly_chart(fig, width="stretch")

    atypiques = filtre[filtre["atypique"]]
    st.subheader(f"Joueurs atypiques : {len(atypiques)}")
    st.write("Un joueur est atypique quand son poste officiel n'est pas le poste le plus fréquent de son profil.")
    st.dataframe(atypiques.sort_values("overall", ascending=False)[colonnes_vues].head(100), hide_index=True)
