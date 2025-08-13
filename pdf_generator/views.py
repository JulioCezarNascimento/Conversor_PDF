import json
from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from django.template.loader import get_template
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

def generate_pdf_from_json(request):
    json_data = request.POST.get('json_data', '{}')

    data = json.loads(json_data)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="generated.pdf"'
    
    p = canvas.Canvas(response, pagesize=letter)
    
    left_margin = 72
    top_margin = 720
    line_height = 20