#!/usr/bin/env python3
"""
Module KPIs Étendus - Complémentaire au Dashboard Principal
Plus de 50 KPIs et visualisations avancées
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

def create_extended_kpis_dashboard():
    """Dashboard avec KPIs étendus et visualisations avancées"""
    
    st.title("CENTRE DE CONTRÔLE - KPIs ÉTENDUS ALGER")
    st.markdown("Interface de monitoring avancé avec plus de 50 indicateurs")
    
    # Section 1: KPIs TEMPS RÉEL
    st.header("1. INDICATEURS TEMPS RÉEL")
    
    col1, col2, col3, col4, col5, col6, col7, col8 = st.columns(8)
    
    with col1:
        st.metric("Ventes Aujourd'hui", "87.3K€", "+5.2%")
    with col2:
        st.metric("Commandes/Heure", "24", "+8")
    with col3:
        st.metric("Panier Moyen", "142€", "+3.8%")
    with col4:
        st.metric("Taux Conversion", "68.3%", "+2.1%")
    with col5:
        st.metric("Stock Critique", "12", "-3")
    with col6:
        st.metric("Livraisons en Cours", "45", "+12")
    with col7:
        st.metric("Retours/24h", "3", "-2")
    with col8:
        st.metric("Satisfaction Live", "4.7/5", "+0.1")

    # Section 2: KPIs COMMERCIAUX
    st.header("2. PERFORMANCE COMMERCIALE")
    
    tab1, tab2, tab3 = st.tabs(["Ventes", "Clients", "Produits"])
    
    with tab1:
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("CA Mensuel", "2.8M€", "+8.7%")
            st.metric("Objectif Atteint", "112%", "+12%")
            st.metric("Croissance YoY", "+18.5%", "+2.3pts")
        
        with col2:
            st.metric("Ventes/Outlet", "4.6K€", "+12%")
            st.metric("Productivité", "156€/h", "+8%")
            st.metric("Efficacité", "92.3%", "+5.1%")
        
        with col3:
            st.metric("Leads Qualifiés", "1,247", "+23%")
            st.metric("Taux Closing", "34.2%", "+6.8%")
            st.metric("Pipeline", "890K€", "+45%")
        
        with col4:
            st.metric("Cross-Selling", "2.3", "+0.4")
            st.metric("Up-Selling", "28%", "+7%")
            st.metric("Repeat Sales", "67%", "+12%")
        
        with col5:
            st.metric("NRR", "115%", "+8%")
            st.metric("GRR", "95%", "+2%")
            st.metric("Churn Rate", "5.2%", "-1.8%")
    
    with tab2:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Clients Actifs", "2,847", "+156")
            st.metric("Nouveaux/Mois", "234", "+45")
            st.metric("Taux Activation", "87%", "+5%")
        
        with col2:
            st.metric("CLV Moyen", "1,845€", "+12%")
            st.metric("CAC", "89€", "-15%")
            st.metric("Ratio CLV/CAC", "20.7", "+5.2")
        
        with col3:
            st.metric("Engagement Score", "78.5", "+8.2")
            st.metric("Fréquence Achat", "4.2/mois", "+0.8")
            st.metric("Durée Vie", "24 mois", "+3")
        
        with col4:
            st.metric("NPS", "72", "+8")
            st.metric("CSAT", "4.6/5", "+0.2")
            st.metric("CES", "2.1/7", "-0.3")
    
    with tab3:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("SKUs Actifs", "847", "+23")
            st.metric("Nouveautés", "34", "+12")
            st.metric("Obsolètes", "12", "-8")
        
        with col2:
            st.metric("Rotation Stock", "4.2x", "+0.8")
            st.metric("Couverture", "45 jours", "-5")
            st.metric("Ruptures", "2.1%", "-0.8%")
        
        with col3:
            st.metric("Marge Produit", "31.8%", "+1.2%")
            st.metric("Top 20 Impact", "68%", "+3%")
            st.metric("Long Tail", "15%", "-2%")
        
        with col4:
            st.metric("Innovation Rate", "8%", "+2%")
            st.metric("Succès Launch", "72%", "+15%")
            st.metric("Cannibalisation", "3.2%", "-1.1%")

    # Section 3: OPÉRATIONS ET LOGISTIQUE
    st.header("3. EXCELLENCE OPÉRATIONNELLE")
    
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    
    with col1:
        st.metric("On-Time Delivery", "95.3%", "+2.1%")
        st.metric("Perfect Order", "89.7%", "+4.2%")
    
    with col2:
        st.metric("Coût Logistique", "8.2%", "-0.5%")
        st.metric("Km/Livraison", "12.4", "-1.8")
    
    with col3:
        st.metric("Efficacité Entrepôt", "94.1%", "+3.2%")
        st.metric("Picking Accuracy", "99.6%", "+0.1%")
    
    with col4:
        st.metric("Retours Qualité", "0.8%", "-0.3%")
        st.metric("Conformité", "98.9%", "+0.5%")
    
    with col5:
        st.metric("Temps Cycle", "2.3h", "-0.4h")
        st.metric("Productivité OPS", "127%", "+12%")
    
    with col6:
        st.metric("Coût Qualité", "1.2%", "-0.3%")
        st.metric("DPMO", "45", "-12")

    # Section 4: RESSOURCES HUMAINES
    st.header("4. CAPITAL HUMAIN")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Effectif", "156", "+8")
        st.metric("Turnover", "8.3%", "-2.1%")
    
    with col2:
        st.metric("Engagement", "82%", "+7%")
        st.metric("Formation/Emp", "32h", "+8h")
    
    with col3:
        st.metric("Performance", "87.5%", "+5.2%")
        st.metric("Absentéisme", "3.1%", "-0.8%")
    
    with col4:
        st.metric("Promotion Interne", "78%", "+15%")
        st.metric("Diversité", "45%", "+8%")
    
    with col5:
        st.metric("Coût/Employé", "45K€", "+2.1%")
        st.metric("ROI Formation", "340%", "+45%")

    # Graphiques avancés
    st.header("5. ANALYSES VISUELLES AVANCÉES")
    
    # Graphique 1: Heatmap correlation matrix
    col1, col2 = st.columns(2)
    
    with col1:
        # Matrice de corrélation des KPIs
        kpis_data = {
            'CA': [100, 85, 72, 68, 45],
            'Satisfaction': [85, 100, 78, 82, 39],
            'Efficacité': [72, 78, 100, 71, 56],
            'Innovation': [68, 82, 71, 100, 49],
            'Coûts': [45, 39, 56, 49, 100]
        }
        
        kpi_names = ['CA', 'Satisfaction', 'Efficacité', 'Innovation', 'Coûts']
        correlation_matrix = np.array([kpis_data[name] for name in kpi_names])
        
        fig = px.imshow(correlation_matrix/100,
                       x=kpi_names, y=kpi_names,
                       color_continuous_scale='RdBu',
                       title="Matrice de Corrélation des KPIs Clés")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Radar chart performance
        categories = ['Ventes', 'Marketing', 'Opérations', 'Finance', 'RH', 'IT', 'Qualité']
        
        values_current = [85, 78, 92, 88, 76, 82, 90]
        values_target = [90, 85, 95, 90, 85, 88, 95]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values_current,
            theta=categories,
            fill='toself',
            name='Performance Actuelle',
            line_color='blue'
        ))
        
        fig.add_trace(go.Scatterpolar(
            r=values_target,
            theta=categories,
            fill='toself',
            name='Objectifs',
            line_color='red'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100])
            ),
            showlegend=True,
            title="Performance vs Objectifs par Domaine"
        )
        
        st.plotly_chart(fig, use_container_width=True)

    # Graphique 2: Analyse de tendance multi-variée
    st.subheader("TENDANCES MULTI-VARIÉES")
    
    # Générer des données de tendance
    dates = pd.date_range('2024-01-01', periods=365, freq='D')
    
    # Tendances simulées
    np.random.seed(42)
    trend = np.cumsum(np.random.randn(365) * 0.1) + 100
    seasonality = 10 * np.sin(2 * np.pi * np.arange(365) / 365.25)
    noise = np.random.randn(365) * 2
    
    ca_trend = trend + seasonality + noise
    satisfaction_trend = 80 + np.cumsum(np.random.randn(365) * 0.05) + 5 * np.sin(2 * np.pi * np.arange(365) / 365.25 + 1)
    efficiency_trend = 85 + np.cumsum(np.random.randn(365) * 0.03) + 3 * np.sin(2 * np.pi * np.arange(365) / 365.25 + 2)
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig.add_trace(go.Scatter(x=dates, y=ca_trend, name="CA (Index)", line=dict(color='blue')), secondary_y=False)
    fig.add_trace(go.Scatter(x=dates, y=satisfaction_trend, name="Satisfaction (%)", line=dict(color='green')), secondary_y=True)
    fig.add_trace(go.Scatter(x=dates, y=efficiency_trend, name="Efficacité (%)", line=dict(color='red')), secondary_y=True)
    
    fig.update_xaxes(title_text="Date")
    fig.update_yaxes(title_text="Index CA", secondary_y=False)
    fig.update_yaxes(title_text="Pourcentage", secondary_y=True)
    fig.update_layout(title="Évolution Annuelle des KPIs Principaux", height=500)
    
    st.plotly_chart(fig, use_container_width=True)

    # Graphique 3: Distribution et outliers
    col1, col2 = st.columns(2)
    
    with col1:
        # Box plot des performances par région
        regions = ['Alger', 'Oran', 'Constantine', 'Blida', 'Annaba'] * 20
        performances = np.concatenate([
            np.random.normal(85, 10, 20),
            np.random.normal(78, 8, 20),
            np.random.normal(82, 12, 20),
            np.random.normal(90, 7, 20),
            np.random.normal(76, 15, 20)
        ])
        
        fig = px.box(x=regions, y=performances,
                    title="Distribution Performance par Région",
                    labels={'y': 'Score Performance (%)', 'x': 'Région'})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Violin plot des ventes
        months = ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun'] * 50
        sales_dist = np.concatenate([
            np.random.normal(2100, 200, 50),
            np.random.normal(2300, 150, 50),
            np.random.normal(2500, 180, 50),
            np.random.normal(2400, 220, 50),
            np.random.normal(2600, 160, 50),
            np.random.normal(2800, 190, 50)
        ])
        
        fig = px.violin(x=months, y=sales_dist,
                       title="Distribution des Ventes Quotidiennes par Mois",
                       labels={'y': 'Ventes (K€)', 'x': 'Mois'})
        st.plotly_chart(fig, use_container_width=True)

    # Tableaux de KPIs détaillés
    st.header("6. TABLEAUX DE BORD DÉTAILLÉS")
    
    tab1, tab2, tab3 = st.tabs(["Performance Outlets", "Analyse Produits", "Métriques Qualité"])
    
    with tab1:
        # Tableau performance outlets
        outlet_data = {
            'Outlet': [f'Outlet {i+1}' for i in range(20)],
            'CA (K€)': np.random.randint(50, 200, 20),
            'Croissance (%)': np.random.normal(8, 5, 20).round(1),
            'Marge (%)': np.random.normal(32, 3, 20).round(1),
            'Satisfaction': np.random.normal(4.5, 0.3, 20).round(1),
            'Performance': np.random.randint(70, 100, 20),
            'Statut': np.random.choice(['Excellent', 'Bon', 'Moyen'], 20)
        }
        
        df_outlets = pd.DataFrame(outlet_data)
        st.dataframe(df_outlets, use_container_width=True)
    
    with tab2:
        # Tableau analyse produits
        product_data = {
            'Produit': [f'Produit {i+1}' for i in range(15)],
            'Ventes (K€)': np.random.randint(100, 800, 15),
            'Marge (%)': np.random.normal(28, 5, 15).round(1),
            'Rotation': np.random.normal(4.2, 1.5, 15).round(1),
            'Stock (jours)': np.random.randint(15, 60, 15),
            'Tendance': np.random.choice(['↗️ Hausse', '↘️ Baisse', '→ Stable'], 15),
            'Catégorie': np.random.choice(['A', 'B', 'C'], 15)
        }
        
        df_products = pd.DataFrame(product_data)
        st.dataframe(df_products, use_container_width=True)
    
    with tab3:
        # Métriques qualité
        quality_data = {
            'Processus': ['Commande', 'Livraison', 'Facturation', 'SAV', 'Retours'],
            'Cible (%)': [98, 95, 99, 90, 85],
            'Réalisé (%)': [97.2, 96.1, 98.8, 92.3, 87.1],
            'Écart': [-0.8, 1.1, -0.2, 2.3, 2.1],
            'Tendance': ['→', '↗️', '→', '↗️', '↗️'],
            'Actions': ['Amélioration process', 'Maintenir', 'Optimisation', 'Formation équipe', 'Nouveau process']
        }
        
        df_quality = pd.DataFrame(quality_data)
        st.dataframe(df_quality, use_container_width=True)

# Fonction utilitaire pour calculs avancés
def calculate_advanced_metrics():
    """Calcule des métriques avancées pour le dashboard"""
    
    # Simulation de calculs complexes
    metrics = {
        'cohort_retention': np.random.rand(12) * 0.3 + 0.7,
        'predictive_churn': np.random.rand(100) * 0.2,
        'customer_segments': {
            'champions': 0.15,
            'loyal': 0.35,
            'potential': 0.25,
            'at_risk': 0.25
        }
    }
    
    return metrics

if __name__ == "__main__":
    create_extended_kpis_dashboard()
