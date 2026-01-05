import pandas as pd

class ControleurGestionIA:
    def calcul_couts_analytiques(self, charges_cg, non_incorp, suppletives):
        """
        Calcul des coûts analytiques.
        charges_cg: Charges de comptabilité générale
        non_incorp: Charges non incorporables
        suppletives: Charges supplétives
        """
        return charges_cg - non_incorp + suppletives

    def hierarchie_couts(self, prix_achat, frais_achat, mod, frais_prod, frais_dist):
        """
        Hiérarchie des coûts.
        prix_achat: Prix d'achat unitaire
        frais_achat: Frais d'achat
        mod: Main d'œuvre directe
        frais_prod: Frais de production
        frais_dist: Frais de distribution
        """
        cout_achat = prix_achat + frais_achat
        cout_production = cout_achat + mod + frais_prod
        cout_revient = cout_production + frais_dist

        return pd.DataFrame({
            "Étape": ["Coût d'Achat", "Coût de Production", "Coût de Revient"],
            "Valeur (DH)": [cout_achat, cout_production, cout_revient]
        })

    def effet_levier(self, re, taux_interet, dette, cp):
        """
        Effet de levier financier.
        re: Rentabilité économique
        taux_interet: Taux d'intérêt
        dette: Montant de la dette
        cp: Capitaux propres
        """
        rf = re + (re - taux_interet) * (dette / cp)
        return rf

    def simulation_levier(self, re, taux_interet, dette_range, cp):
        """
        Simulation de l'effet de levier avec différentes dettes.
        dette_range: Liste de montants de dette
        """
        results = []
        for dette in dette_range:
            rf = self.effet_levier(re, taux_interet, dette, cp)
            results.append({"Dette": dette, "RF (%)": rf * 100})
        return pd.DataFrame(results)

    def analyse_das(self, activites, couts_fixes, couts_variables):
        """
        Analyse DAS (Direct Activity-based costing simulation).
        activites: Liste des activités
        couts_fixes: Liste des coûts fixes par activité
        couts_variables: Liste des coûts variables par activité
        """
        df = pd.DataFrame({
            "Activité": activites,
            "Coûts Fixes": couts_fixes,
            "Coûts Variables": couts_variables,
            "Coûts Totaux": [f + v for f, v in zip(couts_fixes, couts_variables)]
        })
        return df