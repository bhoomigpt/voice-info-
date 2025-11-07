from flask import Flask, render_template, request
from fpdf import FPDF
import wikipedia
import os
import warnings
from transformers import pipeline
from PIL import Image
import requests
from torchvision import models, transforms
import torch

warnings.filterwarnings("ignore", category=UserWarning, module='wikipedia')

app = Flask(__name__)

# ML summarizer
summarizer = pipeline("summarization")

# Optional ML image filter
resnet = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
resnet.eval()
transform = transforms.Compose([
    transforms.Resize((224,224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485,0.456,0.406], std=[0.229,0.224,0.225])
])

def is_relevant_image(url):
    try:
        img = Image.open(requests.get(url, stream=True).raw).convert('RGB')
        img_t = transform(img).unsqueeze(0)
        with torch.no_grad():
            outputs = resnet(img_t)
        return True
    except:
        return False

@app.route('/', methods=['GET', 'POST'])
def home():
    info = ""
    images = []
    pdf_file = ""
    other_results = []

    if request.method == 'POST':
        query = request.form.get('query')
        if query:
            try:
                search_results = wikipedia.search(query)
                page_found = False

                for result in search_results:
                    try:
                        page = wikipedia.page(result, auto_suggest=False)
                        text = page.content
                        info = summarizer(text, max_length=250, min_length=100, do_sample=False)[0]['summary_text']
                        images = [img for img in page.images if img.lower().endswith(('.jpg', '.png'))][:8]
                        page_found = True
                        break
                    except wikipedia.exceptions.DisambiguationError as e:
                        result = e.options[0]
                        page = wikipedia.page(result, auto_suggest=False)
                        text = page.content
                        info = summarizer(text, max_length=250, min_length=100, do_sample=False)[0]['summary_text']
                        images = [img for img in page.images if img.lower().endswith(('.jpg', '.png'))][:8]
                        page_found = True
                        break
                    except:
                        continue

                if len(search_results) > 1:
                    other_results = [r for r in search_results if r != result][:5]

                if not page_found:
                    info = "Sorry, no information found."
                    images = []
                    pdf_file = ""

                # Generate PDF
                if page_found:
                    pdf = FPDF()
                    pdf.add_page()
                    pdf.set_font("Arial", size=12)
                    pdf.multi_cell(0, 8, info)
                    pdf_file = f'static/{query}_info.pdf'
                    pdf.output(pdf_file)

            except:
                info = "Sorry, no information found."
                images = []
                pdf_file = ""

    return render_template('index.html', info=info, images=images, pdf_file=pdf_file, other_results=other_results)

if __name__ == '__main__':
    if not os.path.exists('static'):
        os.makedirs('static')
    app.run(debug=True)
