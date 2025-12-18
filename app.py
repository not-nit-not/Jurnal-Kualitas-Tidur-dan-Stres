import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Konfigurasi visualisasi
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class SleepStressAnalyzer:
    def __init__(self, file_path):
        """
        Inisialisasi analyzer dengan membaca file Excel
        """
        self.df = pd.read_excel(file_path)
        self.clean_data()
        
    def clean_data(self):
        """
        Membersihkan dan memproses data
        """
        # Hapus baris pertama yang berisi instruksi
        self.df = self.df[self.df['Timestamp'].notna()].copy()
        
        # Konversi kolom numerik
        sleep_cols = [
            '1. Saya kesulitan untuk memulai tidur di malam hari.',
            '2. Saya sering terbangun di tengah malam atau terlalu pagi.',
            '3. Saya merasa tidur saya tidak nyenyak.',
            '4. Saya merasa lelah dan tidak bugar saat bangun tidur.',
            '5. Saya membutuhkan tidur siang karena kurang tidur malam hari.',
            '6. Saya merasa kualitas tidur saya mengganggu aktivitas harian.'
        ]
        
        stress_cols = [
            '1. Saya merasa cemas atau tegang.',
            '2. Saya sulit berkonsentrasi karena pikiran tidak tenang.',
            '3. Saya mudah marah atau tersinggung.',
            '4. Saya merasa tertekan oleh pekerjaan / tugas / masalah pribadi.',
            '5. Saya sering mengalami sakit kepala atau keluhan fisik saat stres.',
            '6. Saya merasa kehilangan motivasi atau kelelahan mental.'
        ]
        
        # Konversi ke numerik
        for col in sleep_cols + stress_cols:
            self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
        
        # Hitung skor total
        self.df['Sleep_Quality_Score'] = self.df[sleep_cols].sum(axis=1)
        self.df['Stress_Level_Score'] = self.df[stress_cols].sum(axis=1)
        
    def descriptive_statistics(self):
        """
        Statistik deskriptif untuk skor kualitas tidur dan stres
        """
        print("=" * 80)
        print("STATISTIK DESKRIPTIF")
        print("=" * 80)
        
        stats_data = {
            'Variabel': ['Kualitas Tidur', 'Tingkat Stres'],
            'Mean': [
                self.df['Sleep_Quality_Score'].mean(),
                self.df['Stress_Level_Score'].mean()
            ],
            'Median': [
                self.df['Sleep_Quality_Score'].median(),
                self.df['Stress_Level_Score'].median()
            ],
            'Std Dev': [
                self.df['Sleep_Quality_Score'].std(),
                self.df['Stress_Level_Score'].std()
            ],
            'Min': [
                self.df['Sleep_Quality_Score'].min(),
                self.df['Stress_Level_Score'].min()
            ],
            'Max': [
                self.df['Sleep_Quality_Score'].max(),
                self.df['Stress_Level_Score'].max()
            ]
        }
        
        stats_df = pd.DataFrame(stats_data)
        print(stats_df.to_string(index=False))
        print()
        
        return stats_df
    
    def demographic_analysis(self):
        """
        Analisis berdasarkan demografi
        """
        print("=" * 80)
        print("ANALISIS DEMOGRAFIS")
        print("=" * 80)
        
        # Jenis Kelamin
        print("\n1. Berdasarkan Jenis Kelamin:")
        gender_stats = self.df.groupby('Jenis Kelamin').agg({
            'Sleep_Quality_Score': ['mean', 'std', 'count'],
            'Stress_Level_Score': ['mean', 'std']
        }).round(2)
        print(gender_stats)
        
        # Usia
        print("\n2. Berdasarkan Kelompok Usia:")
        age_stats = self.df.groupby('Usia').agg({
            'Sleep_Quality_Score': ['mean', 'std', 'count'],
            'Stress_Level_Score': ['mean', 'std']
        }).round(2)
        print(age_stats)
        
        # Pekerjaan
        print("\n3. Berdasarkan Pekerjaan/Status:")
        job_stats = self.df.groupby('Pekerjaan / Status').agg({
            'Sleep_Quality_Score': ['mean', 'std', 'count'],
            'Stress_Level_Score': ['mean', 'std']
        }).round(2)
        print(job_stats)
        print()
    
    def correlation_analysis(self):
        """
        Analisis korelasi antara kualitas tidur dan tingkat stres
        """
        print("=" * 80)
        print("ANALISIS KORELASI")
        print("=" * 80)
        
        # Pearson Correlation
        corr, p_value = stats.pearsonr(
            self.df['Sleep_Quality_Score'].dropna(),
            self.df['Stress_Level_Score'].dropna()
        )
        
        print(f"\nKorelasi Pearson:")
        print(f"Koefisien Korelasi (r) = {corr:.4f}")
        print(f"P-value = {p_value:.4f}")
        
        if p_value < 0.05:
            print("Kesimpulan: Terdapat hubungan yang signifikan secara statistik")
        else:
            print("Kesimpulan: Tidak terdapat hubungan yang signifikan secara statistik")
        
        # Interpretasi kekuatan korelasi
        if abs(corr) < 0.3:
            strength = "lemah"
        elif abs(corr) < 0.7:
            strength = "sedang"
        else:
            strength = "kuat"
        
        direction = "positif" if corr > 0 else "negatif"
        print(f"Kekuatan hubungan: {strength} dan {direction}")
        print()
        
        return corr, p_value
    
    def sleep_duration_analysis(self):
        """
        Analisis berdasarkan durasi tidur
        """
        print("=" * 80)
        print("ANALISIS DURASI TIDUR")
        print("=" * 80)
        
        duration_col = '7. Rata-rata durasi tidur malam Anda?'
        
        duration_stats = self.df.groupby(duration_col).agg({
            'Sleep_Quality_Score': ['mean', 'std', 'count'],
            'Stress_Level_Score': ['mean', 'std']
        }).round(2)
        
        print(duration_stats)
        print()
    
    def factor_analysis(self):
        """
        Analisis faktor yang mempengaruhi kualitas tidur
        """
        print("=" * 80)
        print("FAKTOR YANG MEMPENGARUHI KUALITAS TIDUR")
        print("=" * 80)
        
        factor_col = '2. Faktor utama yang mempengaruhi kualitas tidur Anda adalah:'
        
        # Hitung frekuensi setiap faktor
        factors = []
        for val in self.df[factor_col].dropna():
            if isinstance(val, str):
                factors.extend([f.strip() for f in val.split(',')])
        
        factor_counts = pd.Series(factors).value_counts()
        print("\nFrekuensi Faktor:")
        print(factor_counts)
        print()
    
    def create_visualizations(self):
        """
        Membuat visualisasi data
        """
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Analisis Kualitas Tidur dan Tingkat Stres', fontsize=16, fontweight='bold')
        
        # 1. Distribusi Skor Kualitas Tidur
        axes[0, 0].hist(self.df['Sleep_Quality_Score'].dropna(), bins=15, 
                        color='skyblue', edgecolor='black', alpha=0.7)
        axes[0, 0].set_title('Distribusi Skor Kualitas Tidur')
        axes[0, 0].set_xlabel('Skor')
        axes[0, 0].set_ylabel('Frekuensi')
        axes[0, 0].axvline(self.df['Sleep_Quality_Score'].mean(), 
                           color='red', linestyle='--', label='Mean')
        axes[0, 0].legend()
        
        # 2. Distribusi Skor Tingkat Stres
        axes[0, 1].hist(self.df['Stress_Level_Score'].dropna(), bins=15, 
                        color='lightcoral', edgecolor='black', alpha=0.7)
        axes[0, 1].set_title('Distribusi Skor Tingkat Stres')
        axes[0, 1].set_xlabel('Skor')
        axes[0, 1].set_ylabel('Frekuensi')
        axes[0, 1].axvline(self.df['Stress_Level_Score'].mean(), 
                           color='red', linestyle='--', label='Mean')
        axes[0, 1].legend()
        
        # 3. Scatter Plot Korelasi
        axes[0, 2].scatter(self.df['Sleep_Quality_Score'], 
                          self.df['Stress_Level_Score'], 
                          alpha=0.6, s=100, color='green')
        axes[0, 2].set_title('Korelasi: Kualitas Tidur vs Tingkat Stres')
        axes[0, 2].set_xlabel('Skor Kualitas Tidur')
        axes[0, 2].set_ylabel('Skor Tingkat Stres')
        
        # Tambahkan garis regresi
        z = np.polyfit(self.df['Sleep_Quality_Score'].dropna(), 
                      self.df['Stress_Level_Score'].dropna(), 1)
        p = np.poly1d(z)
        axes[0, 2].plot(self.df['Sleep_Quality_Score'].dropna(), 
                       p(self.df['Sleep_Quality_Score'].dropna()), 
                       "r--", alpha=0.8, linewidth=2)
        
        # 4. Berdasarkan Jenis Kelamin
        gender_data = self.df.groupby('Jenis Kelamin')[
            ['Sleep_Quality_Score', 'Stress_Level_Score']].mean()
        gender_data.plot(kind='bar', ax=axes[1, 0], rot=0)
        axes[1, 0].set_title('Rata-rata Skor berdasarkan Jenis Kelamin')
        axes[1, 0].set_ylabel('Rata-rata Skor')
        axes[1, 0].legend(['Kualitas Tidur', 'Tingkat Stres'])
        
        # 5. Berdasarkan Kelompok Usia
        age_data = self.df.groupby('Usia')[
            ['Sleep_Quality_Score', 'Stress_Level_Score']].mean()
        age_data.plot(kind='bar', ax=axes[1, 1], rot=45)
        axes[1, 1].set_title('Rata-rata Skor berdasarkan Usia')
        axes[1, 1].set_ylabel('Rata-rata Skor')
        axes[1, 1].legend(['Kualitas Tidur', 'Tingkat Stres'])
        
        # 6. Box Plot Perbandingan
        data_to_plot = [
            self.df['Sleep_Quality_Score'].dropna(),
            self.df['Stress_Level_Score'].dropna()
        ]
        axes[1, 2].boxplot(data_to_plot, labels=['Kualitas Tidur', 'Tingkat Stres'])
        axes[1, 2].set_title('Box Plot Perbandingan Skor')
        axes[1, 2].set_ylabel('Skor')
        
        plt.tight_layout()
        plt.savefig('analisis_tidur_stres.png', dpi=300, bbox_inches='tight')
        print("Visualisasi disimpan sebagai 'analisis_tidur_stres.png'")
        plt.show()
    
    def generate_report(self):
        """
        Generate laporan lengkap
        """
        print("\n" + "="*80)
        print("LAPORAN ANALISIS DATA KUALITAS TIDUR DAN TINGKAT STRES")
        print("="*80 + "\n")
        
        print(f"Total Responden: {len(self.df)}\n")
        
        # Statistik Deskriptif
        self.descriptive_statistics()
        
        # Analisis Demografis
        self.demographic_analysis()
        
        # Analisis Korelasi
        self.correlation_analysis()
        
        # Analisis Durasi Tidur
        self.sleep_duration_analysis()
        
        # Analisis Faktor
        self.factor_analysis()
        
        # Visualisasi
        print("\nMembuat visualisasi...\n")
        self.create_visualizations()
        
        print("="*80)
        print("ANALISIS SELESAI")
        print("="*80)


# CARA PENGGUNAAN:
if __name__ == "__main__":
    # Ganti dengan path file Excel Anda
    file_path = "data_survei.xlsx"  # Sesuaikan nama file
    
    try:
        # Inisialisasi analyzer
        analyzer = SleepStressAnalyzer(file_path)
        
        # Generate laporan lengkap
        analyzer.generate_report()
        
        # Export hasil ke Excel (opsional)
        with pd.ExcelWriter('hasil_analisis.xlsx') as writer:
            analyzer.df.to_excel(writer, sheet_name='Data Lengkap', index=False)
            
            # Statistik deskriptif
            stats = analyzer.descriptive_statistics()
            stats.to_excel(writer, sheet_name='Statistik', index=False)
        
        print("\nHasil analisis juga disimpan dalam 'hasil_analisis.xlsx'")
        
    except FileNotFoundError:
        print(f"Error: File '{file_path}' tidak ditemukan.")
        print("Pastikan file Excel berada di folder yang sama dengan script ini.")
    except Exception as e:
        print(f"Error: {e}")