from flask import Flask, render_template, request
from fpdf import FPDF
import wikipedia
import os
import warnings

# Suppress Wikipedia/BeautifulSoup parser warnings
warnings.filterwarnings("ignore", category=UserWarning, module='wikipedia')

app = Flask(__name__)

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

                # Try each search result until a valid page is found
                for result in search_results:
                    try:
                        page = wikipedia.page(result)
                        info = wikipedia.summary(result, sentences=8)
                        images = [img for img in page.images if img.lower().endswith(('.jpg', '.png'))][:8]
                        page_found = True
                        break
                    except:
                        continue

                # Show other possible pages (optional)
                if len(search_results) > 1:
                    other_results = [r for r in search_results if r != result][:5]

                if not page_found:
                    info = "Sorry, no information found."
                    images = []
                    pdf_file = ""

                # Generate PDF if info found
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
