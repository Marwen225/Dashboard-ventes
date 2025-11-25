#!/usr/bin/env python3
"""
Analyseur des fichiers Excel KHENCHLA
Ce script analyse en détail le contenu des fichiers Excel pour comprendre leur structure
"""

import pandas as pd
import numpy as np
import openpyxl
from openpyxl import load_workbook
import warnings
warnings.filterwarnings('ignore')

class ExcelAnalyzer:
    def __init__(self):
        self.gtm_file = "GTM Templates - OUTLETS Areas_Sales Associates_and_StockAndSales KHENCHLA V2 PDZ v1.xlsx"
        self.old_file = "OLD Outlet KHENCHLA.xlsx"
        self.gtm_data = {}
        self.old_data = {}
        
    def analyze_excel_structure(self, filename):
        """Analyse la structure d'un fichier Excel"""
        print(f"\n{'='*60}")
        print(f"ANALYSE DÉTAILLÉE: {filename}")
        print(f"{'='*60}")
        
        try:
            # Charger le workbook avec openpyxl pour plus de détails
            wb = load_workbook(filename, data_only=True)
            sheet_names = wb.sheetnames
            
            print(f"\n📋 NOMBRE DE FEUILLES: {len(sheet_names)}")
            print(f"📋 NOMS DES FEUILLES: {sheet_names}")
            
            # Analyser chaque feuille
            all_sheets_data = {}
            
            for sheet_name in sheet_names:
                print(f"\n📄 FEUILLE: {sheet_name}")
                print("-" * 40)
                
                # Lire avec pandas pour l'analyse
                try:
                    df = pd.read_excel(filename, sheet_name=sheet_name)
                    all_sheets_data[sheet_name] = df
                    
                    print(f"   ✅ Dimensions: {df.shape[0]} lignes × {df.shape[1]} colonnes")
                    
                    if df.shape[0] > 0 and df.shape[1] > 0:
                        print(f"   📊 Colonnes:")
                        for i, col in enumerate(df.columns):
                            # Calculer des stats basiques pour chaque colonne
                            non_null_count = df[col].count()
                            null_count = df[col].isnull().sum()
                            data_type = str(df[col].dtype)
                            
                            print(f"      {i+1:2d}. {col}")
                            print(f"          Type: {data_type}")
                            print(f"          Données: {non_null_count} non-nulles, {null_count} nulles")
                            
                            # Afficher quelques valeurs d'exemple (non-nulles)
                            sample_values = df[col].dropna().head(3).tolist()
                            if sample_values:
                                print(f"          Exemples: {sample_values}")
                        
                        print(f"\n   📋 APERÇU DES PREMIÈRES LIGNES:")
                        print(df.head().to_string())
                        
                        # Statistiques descriptives pour les colonnes numériques
                        numeric_cols = df.select_dtypes(include=[np.number]).columns
                        if len(numeric_cols) > 0:
                            print(f"\n   📊 STATISTIQUES NUMÉRIQUES:")
                            print(df[numeric_cols].describe())
                    else:
                        print("   ⚠️  Feuille vide ou sans données")
                        
                except Exception as e:
                    print(f"   ❌ Erreur lors de la lecture: {e}")
            
            return all_sheets_data
            
        except Exception as e:
            print(f"❌ Erreur lors de l'ouverture du fichier: {e}")
            return {}
    
    def compare_files(self):
        """Compare la structure des deux fichiers"""
        print(f"\n{'='*60}")
        print("COMPARAISON DES FICHIERS")
        print(f"{'='*60}")
        
        # Analyser les deux fichiers
        print("\n🔍 Analyse du fichier GTM (Nouveau)...")
        self.gtm_data = self.analyze_excel_structure(self.gtm_file)
        
        print("\n🔍 Analyse du fichier OLD (Ancien)...")
        self.old_data = self.analyze_excel_structure(self.old_file)
        
        # Comparaison
        print(f"\n📊 RÉSUMÉ COMPARATIF:")
        print("-" * 30)
        print(f"GTM (Nouveau): {len(self.gtm_data)} feuille(s)")
        print(f"OLD (Ancien):  {len(self.old_data)} feuille(s)")
        
        # Feuilles communes
        gtm_sheets = set(self.gtm_data.keys())
        old_sheets = set(self.old_data.keys())
        common_sheets = gtm_sheets.intersection(old_sheets)
        
        print(f"\nFeuilles communes: {len(common_sheets)}")
        if common_sheets:
            for sheet in common_sheets:
                print(f"  - {sheet}")
                if sheet in self.gtm_data and sheet in self.old_data:
                    gtm_shape = self.gtm_data[sheet].shape
                    old_shape = self.old_data[sheet].shape
                    print(f"    GTM: {gtm_shape[0]}×{gtm_shape[1]} | OLD: {old_shape[0]}×{old_shape[1]}")
        
        # Feuilles uniques
        gtm_only = gtm_sheets - old_sheets
        old_only = old_sheets - gtm_sheets
        
        if gtm_only:
            print(f"\nFeuilles uniquement dans GTM: {list(gtm_only)}")
        if old_only:
            print(f"\nFeuilles uniquement dans OLD: {list(old_only)}")
    
    def identify_data_types(self):
        """Identifie les types de données dans chaque fichier"""
        print(f"\n{'='*60}")
        print("IDENTIFICATION DES TYPES DE DONNÉES")
        print(f"{'='*60}")
        
        data_categories = {
            'outlets': ['outlet', 'magasin', 'store', 'point de vente'],
            'sales': ['vente', 'sale', 'chiffre', 'ca', 'revenue'],
            'stock': ['stock', 'inventaire', 'inventory'],
            'associates': ['associé', 'vendeur', 'seller', 'employee', 'staff'],
            'areas': ['zone', 'area', 'région', 'territoire'],
            'clients': ['client', 'customer', 'acheteur']
        }
        
        def categorize_sheet(sheet_name, df):
            """Catégorise une feuille selon son nom et contenu"""
            sheet_lower = sheet_name.lower()
            categories = []
            
            for category, keywords in data_categories.items():
                for keyword in keywords:
                    if keyword in sheet_lower:
                        categories.append(category)
                        break
            
            # Analyser aussi les noms de colonnes
            if len(df.columns) > 0:
                cols_text = ' '.join([str(col).lower() for col in df.columns])
                for category, keywords in data_categories.items():
                    for keyword in keywords:
                        if keyword in cols_text and category not in categories:
                            categories.append(category)
                            break
            
            return categories if categories else ['autre']
        
        # Analyser GTM
        print("\n🆕 FICHIER GTM (NOUVEAU):")
        for sheet_name, df in self.gtm_data.items():
            categories = categorize_sheet(sheet_name, df)
            print(f"  📄 {sheet_name} → {categories}")
        
        # Analyser OLD
        print("\n📁 FICHIER OLD (ANCIEN):")
        for sheet_name, df in self.old_data.items():
            categories = categorize_sheet(sheet_name, df)
            print(f"  📄 {sheet_name} → {categories}")
    
    def generate_summary_report(self):
        """Génère un rapport de synthèse"""
        print(f"\n{'='*60}")
        print("RAPPORT DE SYNTHÈSE")
        print(f"{'='*60}")
        
        print("\n📋 CONTENU IDENTIFIÉ:")
        print("-" * 25)
        
        # Calculer les totaux
        total_gtm_rows = sum(df.shape[0] for df in self.gtm_data.values())
        total_old_rows = sum(df.shape[0] for df in self.old_data.values())
        total_gtm_cols = sum(df.shape[1] for df in self.gtm_data.values())
        total_old_cols = sum(df.shape[1] for df in self.old_data.values())
        
        print(f"GTM (Nouveau):")
        print(f"  - {len(self.gtm_data)} feuilles")
        print(f"  - {total_gtm_rows} lignes au total")
        print(f"  - {total_gtm_cols} colonnes au total")
        
        print(f"\nOLD (Ancien):")
        print(f"  - {len(self.old_data)} feuilles")
        print(f"  - {total_old_rows} lignes au total")  
        print(f"  - {total_old_cols} colonnes au total")
        
        print(f"\n📈 ÉVOLUTION:")
        print(f"  - Feuilles: {len(self.gtm_data) - len(self.old_data):+d}")
        print(f"  - Lignes: {total_gtm_rows - total_old_rows:+d}")
        print(f"  - Colonnes: {total_gtm_cols - total_old_cols:+d}")
        
        print(f"\n💡 RECOMMANDATIONS POUR LE DASHBOARD:")
        print("  1. Créer des visualisations pour comparer ancien vs nouveau")
        print("  2. Analyser l'évolution du nombre d'outlets")
        print("  3. Suivre les performances des associés de vente")
        print("  4. Monitorer les niveaux de stock par zone")
        print("  5. Créer des alertes pour les KPIs critiques")

def main():
    """Fonction principale d'analyse"""
    print("🔍 ANALYSEUR DE FICHIERS EXCEL KHENCHLA")
    print("=" * 50)
    
    analyzer = ExcelAnalyzer()
    
    try:
        # Analyse comparative des fichiers
        analyzer.compare_files()
        
        # Identification des types de données
        analyzer.identify_data_types()
        
        # Rapport de synthèse
        analyzer.generate_summary_report()
        
        print(f"\n✅ ANALYSE TERMINÉE!")
        print("📊 Vous pouvez maintenant lancer le dashboard avec:")
        print("   streamlit run sales_dashboard.py")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'analyse: {e}")

if __name__ == "__main__":
    main()
