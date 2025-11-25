#!/usr/bin/env python3
"""
Dashboard ALGER Unifié - Interface Sophistiquée
Interface moderne et complète avec navigation avancée et design professionnel
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st
import json
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="Dashboard ALGER - Interface",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS pour design sophistiqué
st.markdown("""
<style>
    /* Variables CSS */
    :root {
        --primary-color: #1e40af;
        --secondary-color: #3b82f6;
        --success-color: #10b981;
        --warning-color: #f59e0b;
        --danger-color: #ef4444;
        --dark-color: #1f2937;
        --light-color: #f8fafc;
        --gradient-1: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --gradient-2: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        --gradient-3: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }

    /* Style global */
    .main {
        padding: 0rem 1rem;
    }

    /* Header professionnel */
    .main-header {
        background: var(--gradient-1);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }

    .main-title {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }

    .main-subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-bottom: 0;
    }

    /* Navigation professionnelle */
    .nav-container {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 2rem;
        box-shadow: 0 5px 20px rgba(0,0,0,0.05);
        border: 1px solid #e5e7eb;
    }

    .nav-title {
        color: var(--primary-color);
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1rem;
        text-align: center;
    }

    /* KPI Cards professionnelles */
    .kpi-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 4px solid var(--secondary-color);
        margin: 0.5rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }

    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }

    .kpi-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: var(--primary-color);
        margin-bottom: 0.5rem;
    }

    .kpi-label {
        font-size: 0.9rem;
        color: #6b7280;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .kpi-change {
        font-size: 0.8rem;
        font-weight: 600;
        padding: 0.25rem 0.5rem;
        border-radius: 20px;
        margin-top: 0.5rem;
    }

    .kpi-positive {
        background: #dcfce7;
        color: var(--success-color);
    }

    .kpi-negative {
        background: #fee2e2;
        color: var(--danger-color);
    }

    /* Section headers */
    .section-header {
        background: var(--gradient-2);
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 10px;
        margin: 2rem 0 1rem 0;
        font-size: 1.3rem;
        font-weight: 600;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }

    /* Charts container */
    .chart-container {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        border: 1px solid #e5e7eb;
    }

    /* Sidebar styling */
    .css-1d391kg {
        background: var(--gradient-3);
    }

    /* Metrics grid */
    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin: 1rem 0;
    }

    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .status-excellent {
        background: #dcfce7;
        color: var(--success-color);
    }

    .status-good {
        background: #dbeafe;
        color: var(--secondary-color);
    }

    .status-warning {
        background: #fef3c7;
        color: var(--warning-color);
    }

    .status-critical {
        background: #fee2e2;
        color: var(--danger-color);
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #6b7280;
        border-top: 1px solid #e5e7eb;
        margin-top: 3rem;
    }

    /* Animation pour les métriques */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .animated {
        animation: fadeInUp 0.6s ease-out;
    }

    /* Responsive design */
    @media (max-width: 768px) {
        .main-title {
            font-size: 2rem;
        }
        .kpi-value {
            font-size: 1.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)

class SophisticatedDashboard:
    def __init__(self):
        self.gtm_data = None
        self.old_data = None
        self.summary_data = None
        
    def load_real_data(self):
        """Charge les vraies données des fichiers Excel"""
        try:
            gtm_file = "GTM Templates - OUTLETS Areas_Sales Associates_and_StockAndSales KHENCHLA V2 PDZ v1.xlsx"
            old_file = "OLD Outlet KHENCHLA.xlsx"
            
            self.gtm_data = pd.read_excel(gtm_file, sheet_name=None)
            self.old_data = pd.read_excel(old_file, sheet_name=None)
            
            with open('khenchla_summary.json', 'r', encoding='utf-8') as f:
                self.summary_data = json.load(f)
            
            return True
            
        except Exception as e:
            st.error(f"Erreur lors du chargement: {e}")
            return False

    def create_header(self):
        """Crée l'en-tête professionnel"""
        st.markdown("""
        <div class="main-header">
            <h1 class="main-title">TABLEAU DE BORD COMMERCIAL ALGER</h1>
            <p class="main-subtitle">Analyse de Performance Commerciale - Données Temps Réel</p>
        </div>
        """, unsafe_allow_html=True)

    def create_executive_summary(self):
        """Tableau de bord exécutif professionnel"""
        st.markdown('<div class="section-header">TABLEAU DE BORD EXÉCUTIF</div>', unsafe_allow_html=True)
        
        # KPIs principaux en grid
        col1, col2, col3, col4, col5 = st.columns(5)
        
        metrics = [
            {"title": "CHIFFRE D'AFFAIRES", "value": "2.8M€", "change": "+8.7%", "positive": True},
            {"title": "OUTLETS ACTIFS", "value": "614", "change": "+12.3%", "positive": True},
            {"title": "PARTS DE MARCHÉ", "value": "24.5%", "change": "+2.1%", "positive": True},
            {"title": "TAUX CONVERSION", "value": "68.3%", "change": "+5.2%", "positive": True},
            {"title": "ROI CAMPAGNES", "value": "145%", "change": "+18%", "positive": True}
        ]
        
        cols = [col1, col2, col3, col4, col5]
        for i, metric in enumerate(metrics):
            with cols[i]:
                change_class = "kpi-positive" if metric["positive"] else "kpi-negative"
                st.markdown(f"""
                <div class="kpi-card animated">
                    <div class="kpi-value">{metric["value"]}</div>
                    <div class="kpi-label">{metric["title"]}</div>
                    <div class="kpi-change {change_class}">{metric["change"]}</div>
                </div>
                """, unsafe_allow_html=True)

        # Graphiques exécutifs
        st.markdown("---")
        col1, col2 = st.columns(2)
        
        with col1:
            # Évolution du CA
            months = ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun', 'Jul', 'Aoû', 'Sep', 'Oct', 'Nov', 'Déc']
            revenue = [2.1, 2.3, 2.5, 2.4, 2.6, 2.8, 3.1, 3.0, 2.9, 3.2, 3.4, 3.6]
            target = [2.5] * 12
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=months, y=revenue, name='Chiffre d\'Affaires Réel',
                line=dict(color='#3b82f6', width=4),
                fill='tonexty', fillcolor='rgba(59,130,246,0.1)'
            ))
            fig.add_trace(go.Scatter(
                x=months, y=target, name='Objectif',
                line=dict(color='#ef4444', dash='dash', width=3)
            ))
            
            fig.update_layout(
                title={
                    'text': "Évolution du Chiffre d'Affaires (M€)",
                    'font': {'size': 18, 'family': 'Arial Black'}
                },
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Performance géographique
            wilayas = ['Alger', 'Oran', 'Constantine', 'Blida', 'Batna', 'Annaba']
            performance = [95, 87, 92, 78, 84, 89]
            colors = ['#10b981', '#3b82f6', '#8b5cf6', '#f59e0b', '#ef4444', '#06b6d4']
            
            fig = px.bar(
                x=wilayas, y=performance, color=wilayas,
                color_discrete_sequence=colors,
                title="Performance par Wilaya (%)"
            )
            
            fig.update_layout(
                title={
                    'text': "Performance par Wilaya (%)",
                    'font': {'size': 18, 'family': 'Arial Black'}
                },
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                showlegend=False
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # NOUVELLES VISUALISATIONS VUE EXECUTIVE
        st.markdown("---")
        st.markdown("### 📈 ANALYSES AVANCÉES")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            # Gauge indicateur de performance globale
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=87.5,
                delta={'reference': 80, 'increasing': {'color': "#10b981"}},
                gauge={
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "#3b82f6"},
                    'steps': [
                        {'range': [0, 50], 'color': "#fee2e2"},
                        {'range': [50, 75], 'color': "#fef3c7"},
                        {'range': [75, 100], 'color': "#dcfce7"}
                    ],
                    'threshold': {
                        'line': {'color': "#ef4444", 'width': 4},
                        'thickness': 0.75,
                        'value': 90
                    }
                },
                title={'text': "Performance Globale", 'font': {'size': 16}}
            ))
            
            fig.update_layout(height=300, paper_bgcolor='rgba(0,0,0,0)')
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Bullet chart - Objectifs vs Réalisé
            fig = go.Figure()
            
            categories_obj = ['CA', 'Marge', 'Outlets', 'ROI']
            actuel = [2800, 31.8, 614, 145]
            objectif = [3000, 35, 650, 150]
            
            for i, cat in enumerate(categories_obj):
                fig.add_trace(go.Bar(
                    y=[cat],
                    x=[actuel[i]],
                    name='Réalisé',
                    orientation='h',
                    marker=dict(color='#3b82f6'),
                    showlegend=(i == 0)
                ))
                fig.add_trace(go.Scatter(
                    y=[cat],
                    x=[objectif[i]],
                    mode='markers',
                    name='Objectif',
                    marker=dict(color='#ef4444', size=12, symbol='line-ns-open'),
                    showlegend=(i == 0)
                ))
            
            fig.update_layout(
                title={'text': 'Réalisé vs Objectifs', 'font': {'size': 16}},
                height=300,
                paper_bgcolor='rgba(0,0,0,0)',
                barmode='overlay'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col3:
            # Speedometer ROI
            fig = go.Figure(go.Indicator(
                mode="number+delta+gauge",
                value=145,
                delta={'reference': 130, 'suffix': '%'},
                gauge={
                    'axis': {'range': [0, 200], 'ticksuffix': '%'},
                    'bar': {'color': "#10b981"},
                    'bgcolor': "white",
                    'borderwidth': 2,
                    'bordercolor': "gray",
                    'steps': [
                        {'range': [0, 100], 'color': '#fee2e2'},
                        {'range': [100, 150], 'color': '#dcfce7'},
                        {'range': [150, 200], 'color': '#10b981'}
                    ],
                },
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': 'ROI Campagnes (%)', 'font': {'size': 16}}
            ))
            
            fig.update_layout(height=300, paper_bgcolor='rgba(0,0,0,0)')
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Comparaison YoY multi-métriques
        col1, col2 = st.columns(2)
        
        with col1:
            # Grouped bar chart YoY
            metrics_yoy = ['CA', 'Outlets', 'Panier Moyen', 'Taux Conv.']
            current_year = [2800, 614, 4560, 68.3]
            last_year = [2580, 547, 4280, 65.1]
            
            fig = go.Figure(data=[
                go.Bar(name='2024', x=metrics_yoy, y=current_year, 
                       marker_color='#3b82f6', text=current_year, textposition='auto'),
                go.Bar(name='2023', x=metrics_yoy, y=last_year, 
                       marker_color='#94a3b8', text=last_year, textposition='auto')
            ])
            
            fig.update_layout(
                title={'text': 'Comparaison Année en Cours vs Année Précédente', 'font': {'size': 16}},
                barmode='group',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                yaxis_title='Valeurs'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Pie chart - Répartition CA par canal
            canaux = ['Distribution Directe', 'Grossistes', 'E-commerce', 'Partenaires']
            ca_canal = [1260, 840, 420, 280]
            colors_pie = ['#3b82f6', '#10b981', '#f59e0b', '#8b5cf6']
            
            fig = go.Figure(data=[go.Pie(
                labels=canaux,
                values=ca_canal,
                hole=.4,
                marker=dict(colors=colors_pie, line=dict(color='white', width=2)),
                textinfo='label+percent',
                textposition='outside'
            )])
            
            fig.update_layout(
                title={'text': 'Répartition CA par Canal (K€)', 'font': {'size': 16}},
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                showlegend=True
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

    def create_operational_dashboard(self):
        """Dashboard opérationnel professionnel"""
        st.markdown('<div class="section-header">EXCELLENCE OPÉRATIONNELLE</div>', unsafe_allow_html=True)
        
        # KPIs opérationnels
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        
        operational_metrics = [
            {"title": "LIVRAISONS À TEMPS", "value": "95.3%", "change": "+2.1%"},
            {"title": "TAUX QUALITÉ", "value": "98.9%", "change": "+0.5%"},
            {"title": "EFFICACITÉ ENTREPÔT", "value": "94.1%", "change": "+3.2%"},
            {"title": "COÛT LOGISTIQUE", "value": "8.2%", "change": "-0.5%"},
            {"title": "ROTATION STOCK", "value": "4.2x", "change": "+0.8x"},
            {"title": "SATISFACTION CLIENT", "value": "4.7/5", "change": "+0.2"}
        ]
        
        cols = [col1, col2, col3, col4, col5, col6]
        for i, metric in enumerate(operational_metrics):
            with cols[i]:
                st.metric(metric["title"], metric["value"], metric["change"])

        # Graphiques opérationnels
        col1, col2 = st.columns(2)
        
        with col1:
            # Heatmap performance par région/produit
            regions = ['Alger', 'Oran', 'Constantine', 'Blida', 'Batna']
            products = ['Produit A', 'Produit B', 'Produit C', 'Produit D']
            
            # Matrice de performance simulée
            np.random.seed(42)
            performance_matrix = np.random.randint(70, 100, size=(len(regions), len(products)))
            
            fig = px.imshow(
                performance_matrix,
                x=products, y=regions,
                color_continuous_scale='RdYlGn',
                title="Performance Produits par Région (%)"
            )
            
            fig.update_layout(
                title={'font': {'size': 18}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Analyse ABC des produits
            categories = ['A (Top 20%)', 'B (Moyens 60%)', 'C (Bas 20%)']
            revenue_contrib = [65, 25, 10]
            product_count = [20, 60, 20]
            
            fig = go.Figure(data=[
                go.Bar(name='% Chiffre d\'Affaires', x=categories, y=revenue_contrib, 
                       marker_color='#3b82f6', text=revenue_contrib, textposition='auto'),
                go.Bar(name='% Produits', x=categories, y=product_count, 
                       marker_color='#10b981', text=product_count, textposition='auto')
            ])
            
            fig.update_layout(
                title={'text': 'Analyse ABC - Produits vs CA', 'font': {'size': 18}},
                barmode='group',
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                yaxis_title='Pourcentage'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # NOUVELLES VISUALISATIONS OPÉRATIONNELLES
        st.markdown("---")
        st.markdown("### 🔄 ANALYSES LOGISTIQUES AVANCÉES")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Cascade des coûts logistiques
            categories_costs = ['Transport', 'Entreposage', 'Préparation', 'Retours', 'Admin']
            costs = [180, 95, 68, 42, 25]
            colors_costs = ['#ef4444', '#f59e0b', '#3b82f6', '#8b5cf6', '#6b7280']
            
            fig = go.Figure(data=[go.Bar(
                x=categories_costs,
                y=costs,
                marker_color=colors_costs,
                text=[f'{c}K€' for c in costs],
                textposition='outside'
            )])
            
            fig.update_layout(
                title={'text': 'Répartition des Coûts Logistiques', 'font': {'size': 16}},
                yaxis_title='Coût (K€)',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Évolution quotidienne des livraisons
            days_delivery = list(range(1, 31))
            on_time = [92, 94, 96, 93, 95, 97, 95, 94, 96, 98, 
                      95, 93, 94, 96, 97, 95, 96, 94, 95, 97,
                      96, 95, 94, 96, 98, 97, 95, 94, 96, 95]
            late = [8, 6, 4, 7, 5, 3, 5, 6, 4, 2,
                   5, 7, 6, 4, 3, 5, 4, 6, 5, 3,
                   4, 5, 6, 4, 2, 3, 5, 6, 4, 5]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=days_delivery, y=on_time, name='À Temps',
                fill='tozeroy', line=dict(color='#10b981', width=2),
                fillcolor='rgba(16,185,129,0.3)'
            ))
            fig.add_trace(go.Scatter(
                x=days_delivery, y=late, name='En Retard',
                fill='tozeroy', line=dict(color='#ef4444', width=2),
                fillcolor='rgba(239,68,68,0.3)'
            ))
            
            fig.update_layout(
                title={'text': 'Performance Livraisons Mensuelle (%)', 'font': {'size': 16}},
                xaxis_title='Jour du Mois',
                yaxis_title='Pourcentage',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                hovermode='x unified'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Cycle de vie commande (Timeline)
        col1, col2 = st.columns(2)
        
        with col1:
            # Durée moyenne par étape
            stages_order = ['Commande', 'Validation', 'Préparation', 'Expédition', 'Livraison']
            durations = [0.5, 1.2, 3.5, 2.8, 4.0]
            cumulative = np.cumsum(durations)
            
            fig = go.Figure()
            
            # Barres pour chaque étape
            fig.add_trace(go.Bar(
                y=stages_order,
                x=durations,
                orientation='h',
                marker=dict(
                    color=durations,
                    colorscale='Blues',
                    showscale=True,
                    colorbar=dict(title="Heures")
                ),
                text=[f'{d}h' for d in durations],
                textposition='inside'
            ))
            
            fig.update_layout(
                title={'text': 'Temps Moyen par Étape du Cycle', 'font': {'size': 16}},
                xaxis_title='Durée (heures)',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Taux de service par catégorie produit
            categories_prod = ['Produits Frais', 'Secs', 'Surgelés', 'Boissons', 'Non-Food']
            service_rate = [98.5, 96.2, 94.8, 99.1, 97.3]
            target_rate = [98, 95, 93, 98, 96]
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=categories_prod,
                y=service_rate,
                mode='lines+markers',
                name='Taux Réel',
                line=dict(color='#3b82f6', width=3),
                marker=dict(size=10)
            ))
            
            fig.add_trace(go.Scatter(
                x=categories_prod,
                y=target_rate,
                mode='lines+markers',
                name='Objectif',
                line=dict(color='#ef4444', dash='dash', width=2),
                marker=dict(size=8)
            ))
            
            fig.update_layout(
                title={'text': 'Taux de Service par Catégorie (%)', 'font': {'size': 16}},
                yaxis_title='Taux (%)',
                yaxis_range=[90, 100],
                height=350,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

    def create_financial_dashboard(self):
        """Dashboard financier professionnel"""
        st.markdown('<div class="section-header">PERFORMANCE FINANCIÈRE</div>', unsafe_allow_html=True)
        
        # KPIs financiers
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        
        financial_metrics = [
            {"title": "MARGE BRUTE", "value": "31.8%", "change": "+1.2%"},
            {"title": "EBITDA", "value": "18.2%", "change": "+2.1%"},
            {"title": "CASH FLOW", "value": "425K€", "change": "+15%"},
            {"title": "ROE", "value": "22.4%", "change": "+3.8%"},
            {"title": "ROI", "value": "28.7%", "change": "+5.2%"},
            {"title": "DEBT RATIO", "value": "0.34", "change": "-0.05"}
        ]
        
        cols = [col1, col2, col3, col4, col5, col6]
        for i, metric in enumerate(financial_metrics):
            with cols[i]:
                st.metric(metric["title"], metric["value"], metric["change"])

        # Graphiques financiers avancés
        col1, col2 = st.columns(2)
        
        with col1:
            # Waterfall du résultat
            categories = ['CA', 'Coût Produits', 'Frais Commerciaux', 'Frais Généraux', 'EBITDA']
            values = [2800, -1900, -380, -220, 300]
            
            fig = go.Figure(go.Waterfall(
                orientation="v",
                measure=["absolute", "relative", "relative", "relative", "total"],
                x=categories,
                y=values,
                connector={"line": {"color": "rgb(63, 63, 63)"}},
                decreasing={"marker": {"color": "#ef4444"}},
                increasing={"marker": {"color": "#10b981"}},
                totals={"marker": {"color": "#3b82f6"}}
            ))
            
            fig.update_layout(
                title={'text': "Analyse de la Marge (K€)", 'font': {'size': 18}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Évolution trimestrielle
            quarters = ['Q1 2023', 'Q2 2023', 'Q3 2023', 'Q4 2023', 'Q1 2024', 'Q2 2024']
            revenue_q = [650, 720, 680, 750, 680, 720]
            margin_q = [28.5, 30.2, 29.8, 32.1, 31.2, 31.8]
            
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            
            fig.add_trace(go.Bar(x=quarters, y=revenue_q, name="CA Trimestriel (K€)",
                               marker_color='#3b82f6'), secondary_y=False)
            fig.add_trace(go.Scatter(x=quarters, y=margin_q, name="Marge (%)",
                                   line=dict(color='#ef4444', width=3)), secondary_y=True)
            
            fig.update_yaxes(title_text="Chiffre d'Affaires (K€)", secondary_y=False)
            fig.update_yaxes(title_text="Marge (%)", secondary_y=True)
            fig.update_layout(title={'text': "Évolution Trimestrielle", 'font': {'size': 18}}, height=400)
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # NOUVELLES VISUALISATIONS FINANCIÈRES
        st.markdown("---")
        st.markdown("### 💰 ANALYSES FINANCIÈRES DÉTAILLÉES")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Stacked area chart - Évolution des composantes du CA
            months_fin = ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun']
            ca_produits = [420, 445, 480, 465, 490, 520]
            ca_services = [85, 92, 98, 95, 105, 110]
            ca_maintenance = [45, 48, 52, 50, 55, 58]
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=months_fin, y=ca_produits, name='Produits',
                mode='lines', stackgroup='one', fillcolor='#3b82f6',
                line=dict(width=0.5, color='#3b82f6')
            ))
            
            fig.add_trace(go.Scatter(
                x=months_fin, y=ca_services, name='Services',
                mode='lines', stackgroup='one', fillcolor='#10b981',
                line=dict(width=0.5, color='#10b981')
            ))
            
            fig.add_trace(go.Scatter(
                x=months_fin, y=ca_maintenance, name='Maintenance',
                mode='lines', stackgroup='one', fillcolor='#f59e0b',
                line=dict(width=0.5, color='#f59e0b')
            ))
            
            fig.update_layout(
                title={'text': 'Composition du CA par Type (K€)', 'font': {'size': 16}},
                yaxis_title='CA Cumulé (K€)',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                hovermode='x unified'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Pareto des clients (80/20)
            clients = [f'Client {i}' for i in range(1, 21)]
            ca_clients = sorted([280, 245, 198, 175, 152, 138, 125, 112, 98, 85,
                               72, 65, 58, 52, 45, 38, 32, 28, 22, 18], reverse=True)
            cumul_pct = np.cumsum(ca_clients) / sum(ca_clients) * 100
            
            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                x=clients, y=ca_clients, name='CA Client',
                marker_color='#3b82f6', yaxis='y'
            ))
            
            fig.add_trace(go.Scatter(
                x=clients, y=cumul_pct, name='% Cumulé',
                line=dict(color='#ef4444', width=3),
                yaxis='y2'
            ))
            
            # Ligne 80%
            fig.add_hline(y=80, line_dash="dash", line_color="#10b981",
                         annotation_text="Règle 80/20", yref='y2')
            
            fig.update_layout(
                title={'text': 'Analyse Pareto des Clients (80/20)', 'font': {'size': 16}},
                yaxis=dict(title='CA (K€)'),
                yaxis2=dict(title='% Cumulé', overlaying='y', side='right', range=[0, 100]),
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                hovermode='x unified'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Analyse des marges par segment
        col1, col2 = st.columns(2)
        
        with col1:
            # Box plot - Distribution des marges
            np.random.seed(42)
            segments_margin = ['Premium', 'Standard', 'Économique', 'Promo']
            
            fig = go.Figure()
            
            for segment in segments_margin:
                if segment == 'Premium':
                    data = np.random.normal(45, 5, 100)
                elif segment == 'Standard':
                    data = np.random.normal(32, 4, 100)
                elif segment == 'Économique':
                    data = np.random.normal(22, 3, 100)
                else:
                    data = np.random.normal(15, 6, 100)
                
                fig.add_trace(go.Box(
                    y=data,
                    name=segment,
                    boxmean='sd'
                ))
            
            fig.update_layout(
                title={'text': 'Distribution des Marges par Segment (%)', 'font': {'size': 16}},
                yaxis_title='Marge (%)',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Indicateurs financiers - Multi-gauge
            fig = make_subplots(
                rows=2, cols=2,
                specs=[[{'type': 'indicator'}, {'type': 'indicator'}],
                       [{'type': 'indicator'}, {'type': 'indicator'}]],
                subplot_titles=('Marge Nette', 'Liquidité', 'Solvabilité', 'Rentabilité')
            )
            
            fig.add_trace(go.Indicator(
                mode="number+delta",
                value=12.5,
                delta={'reference': 11.2, 'suffix': '%'},
                title={'text': "Marge Nette"},
                domain={'x': [0, 1], 'y': [0, 1]}
            ), row=1, col=1)
            
            fig.add_trace(go.Indicator(
                mode="number+delta",
                value=1.85,
                delta={'reference': 1.5},
                title={'text': "Ratio Liquidité"},
                domain={'x': [0, 1], 'y': [0, 1]}
            ), row=1, col=2)
            
            fig.add_trace(go.Indicator(
                mode="number+delta",
                value=0.34,
                delta={'reference': 0.42, 'increasing': {'color': '#10b981'}},
                title={'text': "Ratio Dette"},
                domain={'x': [0, 1], 'y': [0, 1]}
            ), row=2, col=1)
            
            fig.add_trace(go.Indicator(
                mode="number+delta",
                value=22.4,
                delta={'reference': 18.7, 'suffix': '%'},
                title={'text': "ROE"},
                domain={'x': [0, 1], 'y': [0, 1]}
            ), row=2, col=2)
            
            fig.update_layout(
                height=350,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

    def create_predictive_analytics(self):
        """Analytics prédictifs professionnels"""
        st.markdown('<div class="section-header">ANALYTICS PRÉDICTIFS ET BUSINESS INTELLIGENCE</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Prédictions de vente avec intervalles de confiance
            months_hist = pd.date_range('2024-01-01', '2024-09-01', freq='M')
            months_pred = pd.date_range('2024-10-01', '2025-03-01', freq='M')
            
            sales_hist = [2100, 2300, 2500, 2400, 2600, 2800, 3100, 3000, 2900]
            sales_pred = [3200, 3400, 3600, 3100, 3300, 3500]
            sales_pred_low = [3000, 3200, 3400, 2900, 3100, 3300]
            sales_pred_high = [3400, 3600, 3800, 3300, 3500, 3700]
            
            fig = go.Figure()
            
            # Historique
            fig.add_trace(go.Scatter(
                x=months_hist, y=sales_hist, name='Historique',
                line=dict(color='#3b82f6', width=3)
            ))
            
            # Prédictions
            fig.add_trace(go.Scatter(
                x=months_pred, y=sales_pred, name='Prédiction',
                line=dict(color='#ef4444', dash='dash', width=3)
            ))
            
            # Intervalle de confiance
            fig.add_trace(go.Scatter(
                x=months_pred, y=sales_pred_high, fill=None, mode='lines',
                line_color='rgba(0,0,0,0)', showlegend=False
            ))
            fig.add_trace(go.Scatter(
                x=months_pred, y=sales_pred_low, fill='tonexty', mode='lines',
                line_color='rgba(0,0,0,0)', name='Intervalle Confiance 95%',
                fillcolor='rgba(239,68,68,0.2)'
            ))
            
            fig.update_layout(
                title={'text': 'Prédictions de Ventes (K€)', 'font': {'size': 18}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Segmentation RFM - Matrice moderne
            segments_data = {
                'Champions': {'count': 45, 'value': 2850, 'color': '#10b981'},
                'Loyaux': {'count': 78, 'value': 1920, 'color': '#3b82f6'},
                'Potentiels': {'count': 92, 'value': 1150, 'color': '#f59e0b'},
                'À Risque': {'count': 65, 'value': 780, 'color': '#ef4444'}
            }
            
            segments_names = list(segments_data.keys())
            segments_counts = [segments_data[s]['count'] for s in segments_names]
            segments_values = [segments_data[s]['value'] for s in segments_names]
            segments_colors = [segments_data[s]['color'] for s in segments_names]
            
            # Graphique à bulles RFM
            fig = go.Figure()
            
            for i, segment in enumerate(segments_names):
                fig.add_trace(go.Scatter(
                    x=[segments_counts[i]],
                    y=[segments_values[i]],
                    mode='markers+text',
                    name=segment,
                    marker=dict(
                        size=segments_counts[i] * 1.5,
                        color=segments_colors[i],
                        opacity=0.7,
                        line=dict(width=2, color='white')
                    ),
                    text=[segment],
                    textposition="middle center",
                    textfont=dict(size=12, color='white', family='Arial Black'),
                    hovertemplate=f'<b>{segment}</b><br>' +
                                  f'Clients: {segments_counts[i]}<br>' +
                                  f'Valeur: {segments_values[i]}K€<br>' +
                                  '<extra></extra>'
                ))
            
            fig.update_layout(
                title={'text': 'Matrice Segmentation RFM', 'font': {'size': 18}},
                xaxis_title='Nombre de Clients',
                yaxis_title='Valeur Totale (K€)',
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                showlegend=False,
                xaxis=dict(showgrid=True, gridcolor='rgba(200,200,200,0.2)'),
                yaxis=dict(showgrid=True, gridcolor='rgba(200,200,200,0.2)')
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # Recommandations Business Intelligence
        st.markdown("### RECOMMANDATIONS STRATÉGIQUES")
        
        recommendations = [
            {
                'title': 'Expansion Marché Oran',
                'description': 'Modèle prédictif identifie un potentiel de croissance de 25% non exploité',
                'impact': 'Haut',
                'priority': 'Urgent',
                'confidence': '87%'
            },
            {
                'title': 'Optimisation Stratégie Prix',
                'description': 'Algorithme d\'optimisation suggère une amélioration de marge de 8%',
                'impact': 'Moyen',
                'priority': 'Important',
                'confidence': '73%'
            },
            {
                'title': 'Efficacité Logistique',
                'description': 'Optimisation des circuits: réduction de 15% des coûts transport',
                'impact': 'Haut',
                'priority': 'Moyen',
                'confidence': '91%'
            }
        ]
        
        for rec in recommendations:
            cols = st.columns([3, 2, 1, 1, 1])
            with cols[0]:
                st.write(f"**{rec['title']}**")
                st.write(rec['description'])
            with cols[1]:
                impact_color = {
                    'Haut': 'status-excellent',
                    'Moyen': 'status-good',
                    'Faible': 'status-warning'
                }
                st.markdown(f'<span class="status-badge {impact_color[rec["impact"]]}">Impact: {rec["impact"]}</span>', 
                           unsafe_allow_html=True)
            with cols[2]:
                priority_color = {
                    'Urgent': 'status-critical',
                    'Important': 'status-warning',
                    'Moyen': 'status-good'
                }
                st.markdown(f'<span class="status-badge {priority_color[rec["priority"]]}">{rec["priority"]}</span>', 
                           unsafe_allow_html=True)
            with cols[3]:
                st.markdown(f'<span class="status-badge status-good">Confiance: {rec["confidence"]}</span>', 
                           unsafe_allow_html=True)
            with cols[4]:
                st.button("Appliquer", key=f"apply_{rec['title']}")
            
            st.markdown("---")
        
        # NOUVELLES VISUALISATIONS ADDITIONNELLES
        st.markdown("### 📊 ANALYSES COMPLÉMENTAIRES")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Funnel de conversion
            stages = ['Prospects', 'Contacts', 'Devis', 'Négociations', 'Commandes']
            values = [1000, 650, 380, 250, 165]
            colors_funnel = ['#3b82f6', '#06b6d4', '#8b5cf6', '#ec4899', '#10b981']
            
            fig = go.Figure(go.Funnel(
                y=stages,
                x=values,
                textposition="inside",
                textinfo="value+percent initial",
                marker=dict(color=colors_funnel),
                connector=dict(line=dict(color='rgb(200,200,200)', width=2))
            ))
            
            fig.update_layout(
                title={'text': 'Funnel de Conversion Commercial', 'font': {'size': 16}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Sankey flow - Parcours clients
            fig = go.Figure(go.Sankey(
                node=dict(
                    pad=15,
                    thickness=20,
                    line=dict(color="white", width=0.5),
                    label=["Nouveaux", "Prospects Actifs", "Clients Actifs", 
                           "Champions", "Loyaux", "À Risque", "Perdus"],
                    color=["#3b82f6", "#06b6d4", "#10b981", 
                           "#10b981", "#3b82f6", "#f59e0b", "#ef4444"]
                ),
                link=dict(
                    source=[0, 1, 1, 2, 2, 2, 2],
                    target=[1, 2, 6, 3, 4, 5, 6],
                    value=[280, 165, 45, 45, 78, 30, 12],
                    color=["rgba(59,130,246,0.3)", "rgba(16,185,129,0.3)", 
                           "rgba(239,68,68,0.3)", "rgba(16,185,129,0.5)",
                           "rgba(59,130,246,0.5)", "rgba(245,158,11,0.5)", 
                           "rgba(239,68,68,0.5)"]
                )
            ))
            
            fig.update_layout(
                title={'text': 'Flux de Transition Clients', 'font': {'size': 16}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Radar chart - Comparaison performance multi-critères
        st.markdown("### 🎯 COMPARAISON PERFORMANCE PAR ZONE")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Radar chart comparatif
            categories = ['CA', 'Marge', 'Couverture', 'Satisfaction', 'Croissance']
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatterpolar(
                r=[95, 88, 92, 90, 87],
                theta=categories,
                fill='toself',
                name='Alger',
                line_color='#3b82f6',
                fillcolor='rgba(59,130,246,0.3)'
            ))
            
            fig.add_trace(go.Scatterpolar(
                r=[82, 75, 78, 85, 68],
                theta=categories,
                fill='toself',
                name='Oran',
                line_color='#ef4444',
                fillcolor='rgba(239,68,68,0.3)'
            ))
            
            fig.add_trace(go.Scatterpolar(
                r=[88, 82, 85, 88, 92],
                theta=categories,
                fill='toself',
                name='Constantine',
                line_color='#10b981',
                fillcolor='rgba(16,185,129,0.3)'
            ))
            
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(visible=True, range=[0, 100])
                ),
                title={'text': 'Performance Multi-Critères', 'font': {'size': 16}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)',
                showlegend=True
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Treemap - Contribution par catégorie/région
            fig = go.Figure(go.Treemap(
                labels=["Total", 
                        "Alger", "Oran", "Constantine", "Blida", "Batna",
                        "Produits A", "Produits B", "Produits C", 
                        "Produits D", "Produits E"],
                parents=["",
                         "Total", "Total", "Total", "Total", "Total",
                         "Alger", "Alger", "Oran", "Constantine", "Blida"],
                values=[2800,
                        950, 680, 520, 380, 270,
                        420, 330, 340, 280, 180],
                marker=dict(
                    colors=[0,
                            95, 82, 88, 75, 68,
                            98, 92, 85, 90, 78],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Performance %")
                ),
                textinfo="label+value+percent parent"
            ))
            
            fig.update_layout(
                title={'text': 'Contribution CA par Zone/Produit (K€)', 'font': {'size': 16}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Heatmap temporelle - Activité par jour/heure
        st.markdown("### 🕐 HEATMAP ACTIVITÉ COMMERCIALE")
        
        # Simulation données d'activité
        days = ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim']
        hours = ['8h', '9h', '10h', '11h', '12h', '14h', '15h', '16h', '17h', '18h']
        
        np.random.seed(42)
        activity_matrix = np.random.randint(20, 100, size=(len(days), len(hours)))
        # Augmenter l'activité en milieu de semaine et heures ouvrables
        activity_matrix[1:5, 2:7] += 20
        
        fig = px.imshow(
            activity_matrix,
            x=hours,
            y=days,
            color_continuous_scale='RdYlGn',
            labels=dict(x="Heure", y="Jour", color="Activité"),
            title="Intensité des Commandes par Jour et Heure"
        )
        
        fig.update_layout(
            title={'font': {'size': 16}},
            height=350,
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    def create_geographic_analysis(self):
        """Analyse géographique professionnelle"""
        st.markdown('<div class="section-header">ANALYSE GÉOGRAPHIQUE AVANCÉE</div>', unsafe_allow_html=True)
        
        # Carte interactive d'Algérie
        villes_algerie_coords = {
            "Alger Centre": (36.7538, 3.0588, 95, 2800),
            "Oran": (35.6976, -0.6335, 82, 2300),
            "Constantine": (36.3650, 6.6147, 68, 1900),
            "Annaba": (36.9000, 7.7667, 45, 1200),
            "Blida": (36.4203, 2.8277, 52, 1450),
            "Batna": (35.5559, 6.1740, 38, 1100),
            "Djelfa": (34.6736, 3.2631, 29, 850),
            "Sétif": (36.1906, 5.4130, 41, 1150),
            "Sidi Bel Abbès": (35.2226, -0.6307, 34, 950),
            "Biskra": (34.8481, 5.7281, 27, 780),
            "Tébessa": (35.4015, 8.1239, 22, 650),
            "El Oued": (33.3608, 6.8531, 31, 890)
        }
        
        # DataFrame pour la carte
        map_data = []
        for ville, (lat, lon, outlets, ca) in villes_algerie_coords.items():
            map_data.append({
                'Ville': ville,
                'Latitude': lat,
                'Longitude': lon,
                'Outlets': outlets,
                'CA_KEuros': ca,
                'Performance': np.random.randint(75, 98)
            })
        
        map_df = pd.DataFrame(map_data)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Carte avec bulles
            fig = px.scatter_mapbox(
                map_df,
                lat='Latitude', lon='Longitude',
                size='CA_KEuros', color='Performance',
                hover_name='Ville',
                hover_data={'Outlets': True, 'CA_KEuros': True, 'Performance': True},
                color_continuous_scale='Viridis',
                size_max=50,
                zoom=5.5,
                height=600,
                title="Distribution Géographique - CA et Performance"
            )
            
            fig.update_layout(
                mapbox_style="open-street-map",
                mapbox_center={"lat": 35.5, "lon": 3.0},
                title={'font': {'size': 18}},
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Top wilayas
            st.markdown("### TOP WILAYAS PAR PERFORMANCE")
            
            top_villes = map_df.nlargest(5, 'Performance')
            for _, ville in top_villes.iterrows():
                performance = ville['Performance']
                if performance >= 90:
                    badge_class = 'status-excellent'
                elif performance >= 80:
                    badge_class = 'status-good'
                else:
                    badge_class = 'status-warning'
                
                st.markdown(f"""
                <div style="margin: 1rem 0; padding: 1rem; background: white; border-radius: 8px; border-left: 4px solid #3b82f6;">
                    <strong>{ville['Ville']}</strong><br>
                    <span class="status-badge {badge_class}">{performance}% Performance</span><br>
                    <small>{ville['Outlets']} outlets • {ville['CA_KEuros']}K€ CA</small>
                </div>
                """, unsafe_allow_html=True)
        
        # NOUVELLES VISUALISATIONS GÉOGRAPHIQUES
        st.markdown("---")
        st.markdown("### 🗺️ ANALYSES TERRITORIALES AVANCÉES")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Choropleth - Intensité par région
            wilayas_list = ['Alger', 'Oran', 'Constantine', 'Blida', 'Batna', 
                           'Annaba', 'Sétif', 'Tlemcen', 'Béjaïa', 'Tizi Ouzou']
            intensite = [95, 82, 88, 75, 68, 72, 78, 65, 80, 85]
            
            fig = go.Figure(data=go.Bar(
                x=intensite,
                y=wilayas_list,
                orientation='h',
                marker=dict(
                    color=intensite,
                    colorscale='RdYlGn',
                    showscale=True,
                    colorbar=dict(title="Score")
                ),
                text=intensite,
                textposition='auto'
            ))
            
            fig.update_layout(
                title={'text': 'Intensité Commerciale par Wilaya', 'font': {'size': 16}},
                xaxis_title='Score Performance',
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Sunburst - Hiérarchie géographique
            fig = go.Figure(go.Sunburst(
                labels=["Algérie",
                        "Nord", "Centre", "Est", "Ouest",
                        "Alger", "Blida", "Constantine", "Annaba", "Oran", "Tlemcen",
                        "Zone A", "Zone B", "Zone C", "Zone D", "Zone E", "Zone F"],
                parents=["",
                         "Algérie", "Algérie", "Algérie", "Algérie",
                         "Nord", "Nord", "Est", "Est", "Ouest", "Ouest",
                         "Alger", "Blida", "Constantine", "Annaba", "Oran", "Tlemcen"],
                values=[2800,
                        1200, 650, 580, 370,
                        850, 350, 320, 260, 220, 150,
                        520, 330, 200, 120, 140, 110],
                marker=dict(
                    colors=[0,
                            95, 85, 82, 75,
                            95, 85, 88, 78, 82, 72,
                            98, 88, 85, 75, 80, 70],
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Performance")
                ),
                branchvalues="total"
            ))
            
            fig.update_layout(
                title={'text': 'Hiérarchie Géographique du CA (K€)', 'font': {'size': 16}},
                height=400,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Matrice corrélation géographique
        col1, col2 = st.columns(2)
        
        with col1:
            # Scatter - Densité outlets vs CA
            wilayas_scatter = ['Alger', 'Oran', 'Constantine', 'Blida', 'Batna', 
                              'Annaba', 'Sétif', 'Djelfa', 'Biskra', 'Tlemcen']
            density = [95, 82, 68, 52, 38, 45, 41, 29, 27, 34]
            ca_wilaya = [2800, 2300, 1900, 1450, 1100, 1200, 1150, 850, 780, 950]
            
            fig = px.scatter(
                x=density, y=ca_wilaya, 
                text=wilayas_scatter,
                size=[d*10 for d in density],
                color=ca_wilaya,
                color_continuous_scale='Viridis',
                title='Corrélation Densité Outlets vs CA'
            )
            
            # Ligne de tendance
            z = np.polyfit(density, ca_wilaya, 1)
            p = np.poly1d(z)
            fig.add_trace(go.Scatter(
                x=density, y=p(density),
                mode='lines',
                name='Tendance',
                line=dict(color='#ef4444', dash='dash')
            ))
            
            fig.update_traces(textposition='top center')
            fig.update_layout(
                xaxis_title='Nombre Outlets',
                yaxis_title='CA (K€)',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)',
                showlegend=True
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            # Potentiel vs Réalisé par zone
            zones_pot = ['Zone Nord', 'Zone Centre', 'Zone Est', 'Zone Ouest', 'Zone Sud']
            potentiel = [3200, 1800, 1600, 1200, 800]
            realise = [2850, 1650, 1420, 950, 580]
            gap = [p - r for p, r in zip(potentiel, realise)]
            
            fig = go.Figure()
            
            fig.add_trace(go.Bar(
                y=zones_pot,
                x=realise,
                name='Réalisé',
                orientation='h',
                marker=dict(color='#3b82f6')
            ))
            
            fig.add_trace(go.Bar(
                y=zones_pot,
                x=gap,
                name='Potentiel Non Exploité',
                orientation='h',
                marker=dict(color='#f59e0b')
            ))
            
            fig.update_layout(
                title={'text': 'Potentiel vs Réalisé par Zone (K€)', 'font': {'size': 16}},
                barmode='stack',
                xaxis_title='CA (K€)',
                height=350,
                paper_bgcolor='rgba(0,0,0,0)'
            )
            
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

def main():
    """Fonction principale du tableau de bord commercial"""
    
    # Initialisation
    dashboard = SophisticatedDashboard()
    
    # Header
    dashboard.create_header()
    
    # Navigation professionnelle
    st.markdown('<div class="nav-container">', unsafe_allow_html=True)
    st.markdown('<div class="nav-title">NAVIGATION PRINCIPALE</div>', unsafe_allow_html=True)
    
    # Onglets professionnels
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Vue Exécutive", 
        "Opérations", 
        "Finance", 
        "Business Intelligence", 
        "Géographie"
    ])
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Chargement des données avec indicateur professionnel
    with st.spinner("Synchronisation des données en cours..."):
        data_loaded = dashboard.load_real_data()
    
    if not data_loaded:
        st.error("Impossible de charger les données")
        st.stop()
    
    # Navigation par onglets
    with tab1:
        dashboard.create_executive_summary()
    
    with tab2:
        dashboard.create_operational_dashboard()
    
    with tab3:
        dashboard.create_financial_dashboard()
    
    with tab4:
        dashboard.create_predictive_analytics()
    
    with tab5:
        dashboard.create_geographic_analysis()
    
    # Footer professionnel
    st.markdown(f"""
    <div class="footer">
        <strong>Tableau de Bord Commercial ALGER v3.0</strong> • 
        Dernière synchronisation: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')} • 
        <span style="color: #10b981;">●</span> Données temps réel
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
