import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from controller import ControleurGestionIA
from ai_decision import interpretation_effet_levier, interpretation_hierarchie_couts, generer_rapport
import io
from fpdf import FPDF
import openpyxl

st.set_page_config(page_title="Smart Management Controller", layout="centered")

st.title("🤖 Smart Management Controller")
st.subheader("Assistant intelligent de contrôle de gestion")

app = ControleurGestionIA()

# Sidebar for navigation
menu = st.sidebar.selectbox(
    "Menu",
    ["Accueil", "Hiérarchie des coûts", "Effet de levier financier", "Analyse DAS", "Simulation"]
)

if menu == "Accueil":
    st.write("Bienvenue dans l'assistant intelligent de contrôle de gestion.")
    st.write("Sélectionnez une analyse dans le menu latéral.")

elif menu == "Hiérarchie des coûts":
    st.header("📊 Analyse des coûts")

    prix_achat = st.number_input("Prix d'achat unitaire", 0.0, key="prix_achat")
    frais_achat = st.number_input("Frais d'achat", 0.0, key="frais_achat")
    mod = st.number_input("Main d'œuvre directe", 0.0, key="mod")
    frais_prod = st.number_input("Frais de production", 0.0, key="frais_prod")
    frais_dist = st.number_input("Frais de distribution", 0.0, key="frais_dist")

    if st.button("Calculer les coûts"):
        df = app.hierarchie_couts(prix_achat, frais_achat, mod, frais_prod, frais_dist)
        st.dataframe(df)

        # Graphique
        fig, ax = plt.subplots()
        ax.bar(df["Étape"], df["Valeur (DH)"])
        ax.set_ylabel("Valeur (DH)")
        ax.set_title("Hiérarchie des Coûts")
        st.pyplot(fig)

        # Interprétation IA
        interp = interpretation_hierarchie_couts(df)
        st.info(interp)

        # Rapport
        rapport = generer_rapport(df_couts=df, interpretation=interp)
        st.text_area("Rapport Automatique", rapport, height=200)

        # Export PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt="Rapport de Contrôle de Gestion", ln=True, align='C')
        pdf.multi_cell(0, 10, txt=rapport)
        pdf_output = pdf.output(dest='S').encode('latin1')
        st.download_button("Télécharger PDF", pdf_output, "rapport.pdf", "application/pdf")

        # Export Excel
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Couts', index=False)
        buffer.seek(0)
        st.download_button("Télécharger Excel", buffer, "couts.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

elif menu == "Effet de levier financier":
    st.header("📈 Analyse financière")

    re = st.number_input("Rentabilité économique (ex: 0.11)", 0.0, key="re")
    taux = st.number_input("Taux d'intérêt (ex: 0.09)", 0.0, key="taux")
    dette = st.number_input("Dette", 0.0, key="dette")
    cp = st.number_input("Capitaux propres", 1.0, key="cp")

    if st.button("Analyser"):
        rf = app.effet_levier(re, taux, dette, cp)
        st.metric("Rentabilité Financière", f"{rf*100:.2f}%")

        decision = interpretation_effet_levier(re, taux)
        st.info(decision)

        # Rapport
        rapport = generer_rapport(rf=rf, interpretation=decision)
        st.text_area("Rapport Automatique", rapport, height=200)

        # Export PDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt="Rapport de Contrôle de Gestion", ln=True, align='C')
        pdf.multi_cell(0, 10, txt=rapport)
        pdf_output = pdf.output(dest='S').encode('latin1')
        st.download_button("Télécharger PDF", pdf_output, "rapport.pdf", "application/pdf")

elif menu == "Analyse DAS":
    st.header("📋 Analyse DAS (Direct Activity-based costing)")

    activites = st.text_area("Activités (séparées par des virgules)", "Production, Distribution, Marketing")
    couts_fixes = st.text_area("Coûts Fixes (séparés par des virgules)", "1000, 500, 300")
    couts_variables = st.text_area("Coûts Variables (séparés par des virgules)", "200, 100, 50")

    if st.button("Analyser DAS"):
        act_list = [a.strip() for a in activites.split(',')]
        fix_list = [float(f.strip()) for f in couts_fixes.split(',')]
        var_list = [float(v.strip()) for v in couts_variables.split(',')]

        df_das = app.analyse_das(act_list, fix_list, var_list)
        st.dataframe(df_das)

        # Graphique
        fig, ax = plt.subplots()
        ax.pie(df_das["Coûts Totaux"], labels=df_das["Activité"], autopct='%1.1f%%')
        ax.set_title("Répartition des Coûts par Activité")
        st.pyplot(fig)

elif menu == "Simulation":
    st.header("🔄 Simulation de l'Effet de Levier")

    re = st.number_input("Rentabilité économique", 0.11, key="re_sim")
    taux = st.number_input("Taux d'intérêt", 0.09, key="taux_sim")
    cp = st.number_input("Capitaux propres", 1000.0, key="cp_sim")
    dette_min = st.number_input("Dette minimale", 0.0, key="dette_min")
    dette_max = st.number_input("Dette maximale", 2000.0, key="dette_max")
    steps = st.slider("Nombre d'étapes", 5, 20, 10, key="steps")

    if st.button("Simuler"):
        dette_range = [dette_min + i * (dette_max - dette_min) / (steps - 1) for i in range(steps)]
        df_sim = app.simulation_levier(re, taux, dette_range, cp)
        st.dataframe(df_sim)

        # Graphique
        fig, ax = plt.subplots()
        ax.plot(df_sim["Dette"], df_sim["RF (%)"])
        ax.set_xlabel("Dette")
        ax.set_ylabel("RF (%)")
        ax.set_title("Simulation de l'Effet de Levier")
        st.pyplot(fig)

        # Interprétation
        max_rf = df_sim["RF (%)"].max()
        optimal_dette = df_sim.loc[df_sim["RF (%)"].idxmax(), "Dette"]
        st.success(f"Rentabilité maximale : {max_rf:.2f}% avec une dette de {optimal_dette:.2f}")