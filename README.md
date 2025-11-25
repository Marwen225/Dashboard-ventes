# 📊 Dashboard Ventes - ALGER

## 🚀 Dashboard Commercial Professionnel

Interface moderne et complète d'analyse des ventes avec navigation avancée et design professionnel pour les données commerciales ALGER.

### ✨ Fonctionnalités

#### 🎯 **Vue Exécutive**
- KPIs stratégiques temps réel (CA, ROI, Parts de marché)
- Indicateurs de performance avec gauges professionnelles
- Comparaison objectifs vs réalisé
- Évolution du chiffre d'affaires

#### ⚙️ **Excellence Opérationnelle** 
- Métriques logistiques (livraisons, qualité, rotation stock)
- Analyse du cycle de vie des commandes
- Performance par catégorie de produits
- Analyse ABC (classification Pareto)

#### 💰 **Performance Financière**
- Analyse waterfall des marges
- Indicateurs ROE, ROI, EBITDA
- Comparaison Pareto des clients (80/20)
- Distribution des marges par segment

#### 🧠 **Business Intelligence**
- Segmentation RFM clients (matrice à bulles)
- Funnel de conversion commercial
- Modèles prédictifs avec intervalles de confiance
- Recommandations stratégiques automatisées

#### 🗺️ **Analyse Géographique**
- Cartographie interactive d'Algérie
- Analyse spatiale des performances
- Hiérarchie géographique (Sunburst)
- Corrélation densité/CA

### �️ Technologies Utilisées

- **Python 3.10+**
- **Streamlit** - Interface web
- **Plotly** - Visualisations interactives
- **Pandas** - Manipulation des données
- **NumPy** - Calculs numériques
- **Matplotlib/Seaborn** - Graphiques statiques

### 🏪 Analyse des Outlets
- Évolution du nombre de points de vente
- Comparaison ancien vs nouveau système
- Performance par outlet

### 💰 Analyse des Ventes
- Évolution des ventes mensuelles
- Comparaison avec les objectifs
- Taux de croissance
- Performance vs objectifs

### 📦 Analyse des Stocks
- Niveaux de stock actuels vs minimums
- Alertes pour stocks critiques
- Répartition de la valeur du stock
- Gestion des ruptures

### 👥 Associés de Vente
- Performance individuelle des vendeurs
- Répartition des ventes par zone
- Métriques de productivité
- Tableau de bord des équipes

### 🗺️ Zones Géographiques
- Performance par zone géographique
- Analyse du potentiel de marché
- Ventes par habitant et par outlet
- Cartographie des performances

### 🔄 Comparaison Ancien/Nouveau
- Évolution entre les deux systèmes
- Métriques d'amélioration
- Analyse des gains

## 🚀 Installation et Lancement

### Méthode 1 : Lancement automatique
```bash
./launch_dashboard.sh
```

### Méthode 2 : Lancement manuel

1. **Installer les dépendances**
```bash
pip3 install -r requirements.txt
```

2. **Analyser les fichiers Excel (optionnel)**
```bash
python3 excel_analyzer.py
```

3. **Lancer le dashboard**
```bash
streamlit run sales_dashboard.py
```

4. **Ouvrir dans le navigateur**
- Le dashboard sera accessible à : `http://localhost:8501`

## 📦 Dépendances

- `pandas` : Manipulation des données
- `numpy` : Calculs numériques
- `matplotlib` : Graphiques
- `seaborn` : Visualisations statistiques
- `plotly` : Graphiques interactifs
- `streamlit` : Interface web
- `openpyxl` : Lecture des fichiers Excel
- `xlrd` : Support Excel étendu

## 📁 Structure du Projet

```
├── sales_dashboard.py          # Dashboard principal Streamlit
├── excel_analyzer.py           # Analyseur de structure Excel
├── requirements.txt            # Dépendances Python
├── launch_dashboard.sh         # Script de lancement
├── README.md                   # Documentation
└── *.xlsx                      # Fichiers de données Excel
```

## 🔍 Analyse des Fichiers Excel

Le script `excel_analyzer.py` fournit une analyse détaillée :

### Fichier GTM (Nouveau)
- **Structure** : Template Go-To-Market complet
- **Contenu** : OUTLETS, Areas, Sales Associates, Stock & Sales
- **Version** : KHENCHLA V2 PDZ v1

### Fichier OLD (Ancien)  
- **Structure** : Données historiques des outlets
- **Contenu** : Focus sur les points de vente
- **Usage** : Référence et comparaison

## 📊 Types de Visualisations

### 📈 Graphiques Temporels
- Évolution des ventes dans le temps
- Comparaisons année sur année
- Tendances saisonnières

### 📊 Graphiques de Performance
- Barres comparatives
- Métriques avec évolution
- Indicateurs de performance

### 🥧 Graphiques de Répartition
- Camemberts pour les zones
- Répartition des ventes
- Parts de marché

### 🎯 Graphiques Radar
- Performance multi-critères
- Comparaisons système ancien/nouveau
- Profils de performance

### 📍 Cartes et Zones
- Performance géographique
- Heatmaps de ventes
- Analyse territoriale

## 💡 Insights Générés

### 🏪 Outlets/Points de Vente
- Évolution du nombre d'outlets
- Performance moyenne par outlet
- Identification des outlets les plus performants

### 💰 Performance Commerciale
- Croissance des ventes
- Atteinte des objectifs
- Saisonnalité des ventes

### 👥 Équipes de Vente
- Performance individuelle
- Répartition géographique
- Productivité par vendeur

### 📦 Gestion des Stocks
- Alertes de stock critique
- Optimisation des niveaux
- Valeur immobilisée

### 🗺️ Analyse Géographique
- Potentiel de marché par zone
- Performance territoriale
- Opportunités d'expansion

## 🛠️ Personnalisation

Le dashboard peut être personnalisé pour :
- Ajouter de nouveaux KPIs
- Modifier les seuils d'alerte
- Intégrer de nouvelles sources de données
- Personnaliser les visualisations

## 📞 Support

Pour toute question ou personnalisation du dashboard, contactez l'équipe de développement.

## 🔄 Versions

- **v1.0** : Dashboard initial avec données simulées
- **v2.0** : Intégration des vraies données Excel
- **Futur** : Automatisation et alertes en temps réel

---

*Dashboard créé pour l'analyse des données KHENCHLA - Novembre 2025*
