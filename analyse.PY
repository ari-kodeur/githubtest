
import pandas as pd

df = pd.read_csv("p05_catalogue_depart.csv")
print(df.head())
print("--- Informations ---")
df.info()

print("--- Cases vides ---")
print(df.isna().sum())

print("--- Titres en double ---")
print(df["titre"].duplicated().sum())
print("--- Domaines ---")
print(df["domaine"].value_counts())

print("--- Niveaux ---")
print(df["niveau"].value_counts())

print("--- Langues ---")
print(df["langue"].value_counts())
import seaborn as sns
import matplotlib.pyplot as plt

sns.countplot(data=df, y="domaine")
plt.title("Livres par domaine")
plt.xlabel("Nombre de livres")
plt.xticks([0, 1, 2, 3])
plt.tight_layout()
plt.savefig("domaines.png")
plt.close()

sns.countplot(data=df, y="niveau", order=["débutant", "intermédiaire", "avancé"])
plt.title("Livres par niveau")
plt.xlabel("Nombre de livres")
plt.tight_layout()
plt.savefig("niveaux.png")
plt.close()

sns.countplot(data=df, y="langue")
plt.title("Livres par langue")
plt.xlabel("Nombre de livres")
plt.tight_layout()
plt.savefig("langues.png")
plt.close()

obj = df.assign(objectif=df["objectifs"].str.split(";")).explode("objectif")

sns.countplot(data=obj, y="objectif", order=obj["objectif"].value_counts().index)
plt.title("Fréquence des objectifs")
plt.xlabel("Nombre de livres")
plt.tight_layout()
plt.savefig("objectifs.png")
plt.close()

table = pd.crosstab(df["domaine"], df["niveau"])
table = table[["débutant", "intermédiaire", "avancé"]]

sns.heatmap(table, annot=True, cmap="Blues")
plt.title("Domaine × niveau")
plt.tight_layout()
plt.savefig("domaine_niveau.png")
plt.close()