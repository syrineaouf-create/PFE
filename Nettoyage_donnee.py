import pandas as pd

# Charger les données
file_path = r"C:\Users\syrin\projet pfe\Data\centre_formation_industrie4_5000_jours_dates.csv"
df = pd.read_csv(file_path)

print("="*60)
print("DONNÉES INITIALES")
print("="*60)
print(f"Nombre total de lignes : {len(df)}")
print(f"Colonnes : {list(df.columns)}")
print(f"\nAperçu des données :")
print(df.head())

# =======================================
# NETTOYAGE DES DONNÉES
# =======================================

# Supprimer les colonnes 'annee_inscription' et 'mois_inscription'
df_clean = df.drop(columns=['annee_inscription', 'mois_inscription'])

print("\n" + "="*60)
print("DONNÉES APRÈS NETTOYAGE")
print("="*60)
print(f"Colonnes restantes : {list(df_clean.columns)}")
print(f"Nombre de lignes : {len(df_clean)}")

# Vérifier les valeurs manquantes
print(f"\nValeurs manquantes par colonne :")
print(df_clean.isnull().sum())

# Sauvegarder les données nettoyées
output_path = r"C:\Users\syrin\projet pfe\Data\donnees_nettoyees.csv"
df_clean.to_csv(output_path, index=False)

print("\n" + "="*60)
print("NETTOYAGE TERMINÉ ✓")
print("="*60)
print("\nFichier créé : donnees_nettoyees.csv")