Projeto Machine Learning ADS

Instalar python
Instalar Bibliotecas

Biblioteca	      |   Função
transformers     <->  Carrega o modelo TrOCR da Microsoft
torch            <-> Executa o modelo de machine learning
pillow           <->  Manipula imagens no formato PIL
opencv-python	   <->  Captura vídeo da webcam e exibe janelas
pytesseract      <->  OCR alternativo para comparação (essa é opcional)

--- Criar o arquivo do projeto
- Abrir editor de código (VS Code, PyCharm, Thonny ou outro)
- Criar um novo arquivo com o nome: TradutorDeTextosIlegiveis.py
- copiar e coalr o código completo 

--- Verificar a câmera
- Ver se a camera ta funcionando (so pra garantir)
- É bom testar com o app “Câmera” do Windows ou qualquer outro software de câmera

--- Executar o projeto
No terminal, vá até a pasta onde está o arquivo .py

 |
 v
 
bash
cd caminho/da/pasta
E execute:

 |
 v
 
bash
python TradutorDeTextosIlegiveis.py

--- Como usar o sistema
- A janela da câmera será aberta
- Pressione a tecla s para capturar e transcrever o texto

-- O texto será:Exibido no terminal e mostrado na imagem da câmera, 

-- sera salvo automaticamente nos arquivos abaixo
resultado_ocr.txt
resultado_ocr.csv

NOTA : Pressione q para sair do programa

--- AVISO
- Use boa iluminação
- Mantenha o documento centralizado e estável
- Evite reflexos ou sombras
- Use letras grandes e nítidas digitadas ou impressas mesmo

--- Os resultados serao encontrados em:
- resultado_ocr.txt: cada linha é um texto reconhecido
- resultado_ocr.csv: cada linha é uma célula de planilha com o texto

-- Pode abrir esses arquivos com Bloco de Notas, Excel ou Google Planilhas.
