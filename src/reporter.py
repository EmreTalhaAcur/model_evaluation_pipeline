def print_confusion_matrix(tp, fp, fn, tn):
    """Terminal üzerinde temiz bir Confusion Matrix tablosu çizer."""
    print("\n      [ CONFUSION MATRIX ]")
    print("                      Tahmin Edilen Status")
    print("                      Sağlam(0)   Kusurlu(1)")
    print("  Gerçek  Sağlam(0)  |   {:^5}   |   {:^5}   |".format(tn, fp))
    print("  Durum   Kusurlu(1) |   {:^5}   |   {:^5}   |".format(fn, tp))
    print("  " + "-"*44)

def generate_performance_report(metrics, tp, fp, fn, tn):
    """Tüm metrikleri sektörel bir analiz yorumuyla ekrana basar."""
    print("\n" + "="*50)
    print("         MODEL PERFORMANS VE KALİTE RAPORU")
    print("="*50)
    print(f" -> Genel Doğruluk (Accuracy) : %{metrics['accuracy']*100:.2f}")
    print(f" -> Kesinlik (Precision)      : %{metrics['precision']*100:.2f}  [Yalancı Alarm Oranı Azlığı]")
    print(f" -> Duyarlılık (Recall)       : %{metrics['recall']*100:.2f}  [Kaçırılan Ürün Azlığı]")
    print(f" -> F1-Score                  : {metrics['f1_score']:.4f}  [Genel Denge Puanı]")
    print("-"*50)
    print("📊 Mühendislik Analizi ve İçgörü:")
    
    if metrics['recall'] > 0.90 and metrics['precision'] < 0.70:
        print(" ⚠️ KRİZ: Modelin yakalama oranı (Recall) çok yüksek ama Precision zayıf!")
        print("    Yani model banttaki neredeyse TÜM kusurlu çuvalları yakalıyor ama çok fazla")
        print(f"    sağlam çuvala da 'kusurlu' diyerek yanlış alarm ({fp} adet FP) üretiyor.")
        print("    Öneri: Confidence threshold (güven eşiği) değerini biraz artırın.")
    elif metrics['precision'] > 0.90 and metrics['recall'] < 0.70:
        print(" ⚠️ KRİZ: Modelin dürüstlüğü (Precision) yüksek ama nesne kaçırma oranı (Recall) tehlikeli!")
        print(f"    Model 'kusurlu' dediğinde %90 haklı çıkıyor ancak {fn} adet gerçek kusurlu çuvalı")
        print("    görmeyip gözden kaçırmış (False Negative). Müşteriye hatalı ürün gidebilir!")
        print("    Öneri: Modelin güven eşiğini (threshold) düşürün veya veri artırma (augmentation) yapın.")
    else:
        print(" ✅ BAŞARILI: Precision ve Recall dengesi (F1-Score) son derece kararlı.")
        print("    Model ne gereksiz yanlış alarm üretiyor ne de banttaki kusurları ıskalıyor.")