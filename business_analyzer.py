#!/usr/bin/env python3
"""
Analyseur personnalisé des données Excel KHENCHLA
Analyse détaillée et génération de métriques business
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

class KHENCHLABusinessAnalyzer:
    def __init__(self):
        self.gtm_file = "GTM Templates - OUTLETS Areas_Sales Associates_and_StockAndSales KHENCHLA V2 PDZ v1.xlsx"
        self.old_file = "OLD Outlet KHENCHLA.xlsx"
        self.gtm_data = {}
        self.old_data = {}
        
    def load_all_data(self):
        """Charge toutes les données des fichiers Excel"""
        print("🔄 Chargement des données...")
        
        try:
            # Charger GTM
            self.gtm_data = pd.read_excel(self.gtm_file, sheet_name=None)
            print(f"✅ GTM chargé: {len(self.gtm_data)} feuilles")
            
            # Charger OLD
            self.old_data = pd.read_excel(self.old_file, sheet_name=None)
            print(f"✅ OLD chargé: {len(self.old_data)} feuilles")
            
            return True
        except Exception as e:
            print(f"❌ Erreur: {e}")
            return False
    
    def analyze_outlets_evolution(self):
        """Analyse l'évolution des outlets"""
        print("\n🏪 ANALYSE DES OUTLETS")
        print("=" * 40)
        
        # Données GTM (nouveau)
        if 'SA' in self.gtm_data:
            sa_df = self.gtm_data['SA']
            gtm_outlets = len(sa_df)
            print(f"📈 Nouveau système (GTM): {gtm_outlets} outlets")
            
            # Analyse par zone
            if 'Works Within Area' in sa_df.columns:
                zones_gtm = sa_df['Works Within Area'].value_counts()
                print("📊 Répartition par zone (GTM):")
                for zone, count in zones_gtm.head().items():
                    print(f"   - {zone}: {count} outlets")
        
        # Données OLD (ancien)
        if 'Feuil2' in self.old_data:
            old_df = self.old_data['Feuil2']
            old_outlets = len(old_df)
            print(f"\n📉 Ancien système (OLD): {old_outlets} outlets")
            
            # Analyse par zone
            if 'Name' in old_df.columns:
                zones_old = old_df['Name'].value_counts()
                print("📊 Répartition par zone (OLD):")
                for zone, count in zones_old.head().items():
                    print(f"   - {zone}: {count} outlets")
        
        # Évolution
        if 'SA' in self.gtm_data and 'Feuil2' in self.old_data:
            evolution = gtm_outlets - old_outlets
            evolution_pct = (evolution / old_outlets) * 100 if old_outlets > 0 else 0
            
            print(f"\n📈 ÉVOLUTION:")
            print(f"   Différence: {evolution:+d} outlets")
            print(f"   Croissance: {evolution_pct:+.1f}%")
    
    def analyze_geographic_coverage(self):
        """Analyse la couverture géographique"""
        print("\n🗺️ ANALYSE GÉOGRAPHIQUE")
        print("=" * 40)
        
        if 'Area' in self.gtm_data:
            areas_df = self.gtm_data['Area']
            
            # Types de zones
            area_types = areas_df['Area Type'].value_counts()
            print("📍 Types de zones:")
            for area_type, count in area_types.items():
                print(f"   - {area_type}: {count}")
            
            # Hiérarchie géographique
            print("\n🌍 Hiérarchie géographique:")
            for _, row in areas_df.head(10).iterrows():
                if pd.notna(row.get('Within Area')):
                    print(f"   - {row['Name']} ← {row['Within Area']} ({row['Area Type']})")
    
    def analyze_sales_associates(self):
        """Analyse les associés de vente"""
        print("\n👥 ANALYSE DES ASSOCIÉS DE VENTE")
        print("=" * 40)
        
        if 'SA' in self.gtm_data:
            sa_df = self.gtm_data['SA']
            
            # Types d'associés
            sa_types = sa_df['Sales Associate Type'].value_counts()
            print("👔 Types d'associés de vente:")
            for sa_type, count in sa_types.items():
                print(f"   - {sa_type}: {count}")
            
            # Répartition par zone
            if 'Works Within Area' in sa_df.columns:
                zone_distribution = sa_df['Works Within Area'].value_counts()
                print(f"\n📊 Répartition par zone (top 5):")
                for zone, count in zone_distribution.head().items():
                    print(f"   - {zone}: {count} associés")
            
            # Informations contact
            contacts_with_phone = sa_df['Contact_Phone'].count()
            total_contacts = len(sa_df)
            phone_coverage = (contacts_with_phone / total_contacts) * 100
            
            print(f"\n📞 Couverture téléphonique:")
            print(f"   - {contacts_with_phone}/{total_contacts} contacts ({phone_coverage:.1f}%)")
    
    def analyze_products_and_brands(self):
        """Analyse des produits et marques"""
        print("\n🛍️ ANALYSE DES PRODUITS ET MARQUES")
        print("=" * 40)
        
        if 'Item' in self.gtm_data:
            items_df = self.gtm_data['Item']
            
            print(f"📦 Total produits: {len(items_df)}")
            
            # Produits vendables
            sellable_items = items_df[items_df['IsSellable'] == 1]
            print(f"💰 Produits vendables: {len(sellable_items)}")
            
            # Marques Promasidor
            promasidor_items = items_df[items_df['IsPromasidor'] == 1]
            print(f"🏷️ Produits Promasidor: {len(promasidor_items)}")
            
            # Exemples de produits
            print(f"\n📋 Exemples de produits:")
            for _, item in items_df.head(5).iterrows():
                print(f"   - {item['Code']}: {item['Description'][:60]}...")
        
        if 'CategoryBrand' in self.gtm_data:
            brands_df = self.gtm_data['CategoryBrand']
            
            print(f"\n🏪 Catégories/Marques: {len(brands_df)}")
            
            # Marques Promasidor
            promasidor_brands = brands_df[brands_df['IsPromasidor'] == 1]
            print(f"🎯 Marques Promasidor: {len(promasidor_brands)}")
            
            print(f"\n📊 Principales marques:")
            for _, brand in brands_df.head(10).iterrows():
                brand_type = "🟢 Promasidor" if brand['IsPromasidor'] == 1 else "🔷 Autre"
                print(f"   - {brand['Name']} ({brand_type})")
    
    def analyze_sales_conditions(self):
        """Analyse des conditions de vente"""
        print("\n💰 ANALYSE DES CONDITIONS DE VENTE")
        print("=" * 40)
        
        if 'SalesCondition (Bundles)' in self.gtm_data:
            bundles_df = self.gtm_data['SalesCondition (Bundles)']
            
            print(f"🎁 Bundles configurés: {len(bundles_df)}")
            
            for _, bundle in bundles_df.iterrows():
                print(f"   - {bundle['Name']}")
                print(f"     Période: {bundle['DateFrom'].strftime('%d/%m/%Y')} → {bundle['DateTo'].strftime('%d/%m/%Y')}")
                print(f"     Zone: {bundle['Works Within Area']}")
        
        if 'SalesConditionLine (Targets)' in self.gtm_data:
            targets_df = self.gtm_data['SalesConditionLine (Targets)']
            
            print(f"\n🎯 Objectifs configurés: {len(targets_df)}")
            
            for _, target in targets_df.iterrows():
                print(f"   - {target['Name']}")
                print(f"     Objectif: {target['Target_Qty']:,} unités")
                print(f"     Période: {target['NumberSalesDaysInPeriod']} jours de vente")
    
    def generate_business_insights(self):
        """Génère des insights business"""
        print("\n💡 INSIGHTS BUSINESS")
        print("=" * 40)
        
        insights = []
        
        # Analyse de la croissance
        if 'SA' in self.gtm_data and 'Feuil2' in self.old_data:
            gtm_outlets = len(self.gtm_data['SA'])
            old_outlets = len(self.old_data['Feuil2'])
            
            if gtm_outlets > old_outlets:
                growth = ((gtm_outlets - old_outlets) / old_outlets) * 100
                insights.append(f"📈 Croissance des outlets: +{growth:.1f}% ({gtm_outlets - old_outlets} nouveaux outlets)")
            
        # Analyse de la couverture produit
        if 'Item' in self.gtm_data:
            items_df = self.gtm_data['Item']
            total_products = len(items_df)
            promasidor_products = len(items_df[items_df['IsPromasidor'] == 1])
            promasidor_ratio = (promasidor_products / total_products) * 100
            
            insights.append(f"🏷️ Portfolio produits: {promasidor_ratio:.1f}% Promasidor ({promasidor_products}/{total_products})")
        
        # Analyse géographique
        if 'Area' in self.gtm_data:
            areas_df = self.gtm_data['Area']
            zones_count = len(areas_df[areas_df['Area Type'] == 'Distributor Territory (Zone)'])
            
            insights.append(f"🗺️ Couverture territoriale: {zones_count} zones de distribution actives")
        
        # Analyse des équipes
        if 'SA' in self.gtm_data:
            sa_df = self.gtm_data['SA']
            team_coverage = sa_df['Contact_Phone'].count() / len(sa_df) * 100
            
            insights.append(f"📞 Couverture équipes: {team_coverage:.1f}% des associés avec contact téléphonique")
        
        # Affichage des insights
        print("\n🎯 POINTS CLÉS:")
        for i, insight in enumerate(insights, 1):
            print(f"   {i}. {insight}")
        
        # Recommandations
        print(f"\n💼 RECOMMANDATIONS:")
        print("   1. Optimiser la couverture téléphonique des équipes")
        print("   2. Standardiser les processus de collecte de données")
        print("   3. Mettre en place des KPIs de performance par zone")
        print("   4. Développer le monitoring en temps réel des ventes")
        print("   5. Créer des tableaux de bord par niveau hiérarchique")
    
    def export_summary_data(self):
        """Exporte des données de synthèse pour le dashboard"""
        print("\n📁 EXPORT DES DONNÉES DE SYNTHÈSE")
        print("=" * 40)
        
        summary_data = {}
        
        # Résumé outlets
        if 'SA' in self.gtm_data and 'Feuil2' in self.old_data:
            summary_data['outlets_gtm'] = len(self.gtm_data['SA'])
            summary_data['outlets_old'] = len(self.old_data['Feuil2'])
            summary_data['outlets_growth'] = summary_data['outlets_gtm'] - summary_data['outlets_old']
        
        # Résumé produits
        if 'Item' in self.gtm_data:
            items_df = self.gtm_data['Item']
            summary_data['total_products'] = len(items_df)
            summary_data['promasidor_products'] = len(items_df[items_df['IsPromasidor'] == 1])
        
        # Résumé zones
        if 'Area' in self.gtm_data:
            areas_df = self.gtm_data['Area']
            summary_data['total_areas'] = len(areas_df)
            summary_data['distribution_zones'] = len(areas_df[areas_df['Area Type'] == 'Distributor Territory (Zone)'])
        
        # Sauvegarder en JSON pour le dashboard
        import json
        
        with open('khenchla_summary.json', 'w', encoding='utf-8') as f:
            json.dump(summary_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Données exportées dans khenchla_summary.json")
        print(f"📊 Métriques disponibles: {list(summary_data.keys())}")
        
        return summary_data
    
    def run_complete_analysis(self):
        """Lance l'analyse complète"""
        print("🚀 ANALYSE BUSINESS COMPLÈTE - KHENCHLA")
        print("=" * 50)
        
        if not self.load_all_data():
            return False
        
        # Analyses sectorielles
        self.analyze_outlets_evolution()
        self.analyze_geographic_coverage()
        self.analyze_sales_associates()
        self.analyze_products_and_brands()
        self.analyze_sales_conditions()
        
        # Insights et recommandations
        self.generate_business_insights()
        
        # Export pour dashboard
        summary = self.export_summary_data()
        
        print(f"\n✅ ANALYSE TERMINÉE!")
        print(f"📊 Dashboard disponible à: http://localhost:8501")
        
        return summary

def main():
    """Fonction principale"""
    analyzer = KHENCHLABusinessAnalyzer()
    analyzer.run_complete_analysis()

if __name__ == "__main__":
    main()
