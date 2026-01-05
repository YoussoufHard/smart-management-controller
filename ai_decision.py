def interpretation_effet_levier(re, taux_interet):
    """
    Interprétation de l'effet de levier.
    re: Rentabilité économique
    taux_interet: Taux d'intérêt
    """
    if re > taux_interet:
        return "Effet de levier POSITIF : l'endettement améliore la rentabilité. Recommandation : Augmenter l'endettement pour optimiser les capitaux propres."
    elif re < taux_interet:
        return "Effet de MASSUE : risque financier élevé. Recommandation : Réduire l'endettement ou renégocier les taux d'intérêt."
    else:
        return "Effet de levier NUL : situation neutre. Recommandation : Surveiller l'évolution des taux et de la rentabilité."

def interpretation_hierarchie_couts(df):
    """
    Interprétation de la hiérarchie des coûts.
    df: DataFrame avec les coûts
    """
    cout_achat = df.loc[df["Étape"] == "Coût d'Achat", "Valeur (DH)"].values[0]
    cout_prod = df.loc[df["Étape"] == "Coût de Production", "Valeur (DH)"].values[0]
    cout_revient = df.loc[df["Étape"] == "Coût de Revient", "Valeur (DH)"].values[0]

    marge_achat = cout_prod - cout_achat
    marge_prod = cout_revient - cout_prod

    interpretation = f"Analyse des coûts :\n"
    interpretation += f"- Coût d'achat : {cout_achat:.2f} DH\n"
    interpretation += f"- Coût de production : {cout_prod:.2f} DH (Marge ajoutée : {marge_achat:.2f} DH)\n"
    interpretation += f"- Coût de revient : {cout_revient:.2f} DH (Marge distribution : {marge_prod:.2f} DH)\n"

    if marge_achat > marge_prod:
        interpretation += "Recommandation : Optimiser les frais de production pour améliorer la marge."
    else:
        interpretation += "Recommandation : Réduire les frais de distribution pour maximiser les profits."

    return interpretation

def generer_rapport(df_couts=None, rf=None, interpretation=None):
    """
    Génération automatique d'un rapport de gestion.
    """
    rapport = "Rapport de Contrôle de Gestion\n\n"

    if df_couts is not None:
        rapport += "Hiérarchie des Coûts :\n"
        rapport += df_couts.to_string(index=False) + "\n\n"
        rapport += interpretation + "\n\n"

    if rf is not None:
        rapport += f"Rentabilité Financière : {rf*100:.2f}%\n"
        rapport += interpretation + "\n"

    return rapport