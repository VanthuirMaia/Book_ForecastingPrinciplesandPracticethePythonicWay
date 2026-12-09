import pypdf
import sys
try:
    reader = pypdf.PdfReader('d:\\Book_ForecastingPrinciplesandPracticethePythonicWay\\data\\4 Recursos de séries temporais – Previsão_ Princípios e Prática, ao estilo Python_.pdf')
    with open('d:\\Book_ForecastingPrinciplesandPracticethePythonicWay\\data\\cap4_extrato.txt', 'w', encoding='utf-8') as f:
        for i, page in enumerate(reader.pages):
            f.write(page.extract_text() + '\n\n')
except Exception as e:
    with open('d:\\Book_ForecastingPrinciplesandPracticethePythonicWay\\data\\cap4_extrato.txt', 'w', encoding='utf-8') as f:
        f.write(str(e))
