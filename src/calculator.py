def compute_confusion_matrix_elements(y_true, y_pred):
    """Gerçek ve tahmin edilen listeleri kıyaslayarak TP, FP, FN, TN değerlerini döngüyle bulur."""
    tp, fp, fn, tn = 0, 0, 0, 0
    
    for gt, pred in zip(y_true, y_pred):
        if gt == 1 and pred == 1:
            tp += 1
        elif gt == 0 and pred == 1:
            fp += 1
        elif gt == 1 and pred == 0:
            fn += 1
        elif gt == 0 and pred == 0:
            tn += 1
            
    return tp, fp, fn, tn

def calculate_metrics(tp, fp, fn, tn):
    """Bulunan temel değerlerden Precision, Recall ve F1-Score hesaplar."""
    # Sıfıra bölünme hatalarını (ZeroDivisionError) engellemek için küçük bir emniyet payı (epsilon) ekliyoruz
    epsilon = 1e-7
    
    precision = tp / (tp + fp + epsilon)
    recall = tp / (tp + fn + epsilon)
    f1_score = 2 * (precision * recall) / (precision + recall + epsilon)
    
    # Genel doğruluk (Accuracy) oranını da ekleyelim
    accuracy = (tp + tn) / (tp + fp + fn + tn + epsilon)
    
    return {
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score,
        "accuracy": accuracy
    }