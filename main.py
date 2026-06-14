from src.calculator import compute_confusion_matrix_elements, calculate_metrics
from src.reporter import print_confusion_matrix, generate_performance_report

def main():
    # TEST VERİ SETİ SİMÜLASYONU (20 Adet Un Çuvalı)
    # 0 = Sağlam Çuval, 1 = Kusurlu/Defektli Çuval
    y_true = [0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1] # Fabrikadaki gerçek durum
    
    # Modelimizin yaptığı tahminler (Bolca Yanlış Alarm - FP içeren bir senaryo)
    y_pred = [0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1]

    # 1. Adım: Elemanları döngüyle ayıkla (TP, FP, FN, TN)
    tp, fp, fn, tn = compute_confusion_matrix_elements(y_true, y_pred)
    
    # 2. Adım: Formülleri çalıştırıp başarı yüzdelerini al
    metrics = calculate_metrics(tp, fp, fn, tn)
    
    # 3. Adım: Röntgeni (Confusion Matrix) ekrana bas
    print_confusion_matrix(tp, fp, fn, tn)
    
    # 4. Adım: Mühendislik yorumu içeren performans raporunu üret
    generate_performance_report(metrics, tp, fp, fn, tn)

if __name__ == "__main__":
    main()