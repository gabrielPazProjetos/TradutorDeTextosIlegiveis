# Importa as bibliotecas necessárias
import cv2  # Para capturar vídeo da webcam e manipular imagens
import torch  # Para usar o modelo de machine learning
import re  # Para expressões regulares (limpeza de texto)
import unicodedata  # Para remover acentos
import csv  # Para salvar resultados em arquivo CSV
from PIL import Image  # Para manipular imagens no formato PIL
from transformers import TrOCRProcessor, VisionEncoderDecoderModel  # Modelo TrOCR da Microsoft

# Remove acentos, números e converte tudo para letras maiúsculas
def clean_text(text):
    text = unicodedata.normalize('NFD', text)  # Separa letras de acentos
    text = text.encode('ascii', 'ignore').decode('utf-8')  # Remove os acentos
    text = re.sub(r'[^A-Z ]', '', text.upper())  # Remove tudo que não for letra maiúscula ou espaço
    return text

# Salva o texto limpo em um arquivo .txt
def salvar_txt(texto, arquivo="resultado_ocr.txt"):
    with open(arquivo, "a", encoding="utf-8") as f:
        f.write(texto + "\n")
    print(f"Texto salvo em {arquivo}")

# Salva o texto limpo em um arquivo .csv
def salvar_csv(texto, arquivo="resultado_ocr.csv"):
    with open(arquivo, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([texto])
    print(f"Texto exportado para {arquivo}")

# Carrega o processador e o modelo pré-treinado TrOCR da Microsoft
processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-base-handwritten")

# Inicia a captura de vídeo da webcam (dispositivo 0)
cap = cv2.VideoCapture(0)
print("Pressione 's' para capturar e transcrever. Pressione 'q' para sair.")

while True:
    ret, frame = cap.read()  # Lê um frame da câmera
    if not ret:
        break  # Se não conseguir capturar, sai do loop

    cv2.imshow("OCR em tempo real", frame)  # Mostra o vídeo ao vivo

    key = cv2.waitKey(1) & 0xFF  # Espera por uma tecla pressionada

    if key == ord('s'):  # Se a tecla for 's', faz a captura e OCR
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # Converte de BGR (OpenCV) para RGB (PIL)
        pil_img = Image.fromarray(img_rgb)  # Converte para imagem PIL

        # Processa a imagem com o modelo TrOCR
        pixel_values = processor(images=pil_img, return_tensors="pt").pixel_values
        generated_ids = model.generate(pixel_values)
        transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

        # Limpa o texto reconhecido
        cleaned = clean_text(transcription)
        print("\nTexto original:", transcription)
        print("Texto limpo:", cleaned)

        # Mostra o texto limpo sobre a imagem
        cv2.putText(frame, cleaned, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Texto reconhecido", frame)
        cv2.waitKey(3000)  # Espera 3 segundos para o usuário ver o resultado

        # Salva o texto em arquivos
        salvar_txt(cleaned)
        salvar_csv(cleaned)

    elif key == ord('q'):  # Se a tecla for 'q', encerra o programa
        break
# Libera a câmera e fecha todas as janelas
cap.release()
cv2.destroyAllWindows()
