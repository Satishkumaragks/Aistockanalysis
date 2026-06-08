"""PDF report generation utility."""
from io import BytesIO
from datetime import datetime
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY


def generate_pdf_report(report_text: str, ticker: str) -> bytes:
    """
    Convert markdown-formatted report text to PDF.
    
    Args:
        report_text: Markdown-formatted analysis report
        ticker: Stock ticker symbol
    
    Returns:
        PDF as bytes
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Custom styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3a8a'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=6,
        spaceBefore=6,
        fontName='Helvetica-Bold',
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    )
    
    # Build PDF elements
    elements = []
    
    # Header
    elements.append(Paragraph(f"Stock Analysis Report: {ticker}", title_style))
    elements.append(Paragraph(f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Parse markdown and convert to PDF
    lines = report_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # Skip empty lines
        if not line:
            elements.append(Spacer(1, 0.1*inch))
            i += 1
            continue
        
        # Heading 1 (# Title)
        if line.startswith('# '):
            text = line[2:].strip()
            elements.append(Paragraph(text, title_style))
            elements.append(Spacer(1, 0.15*inch))
        
        # Heading 2 (## Section)
        elif line.startswith('## '):
            text = line[3:].strip()
            elements.append(Paragraph(text, heading_style))
        
        # Heading 3 (### Subsection)
        elif line.startswith('### '):
            text = line[4:].strip()
            elements.append(Paragraph(text, heading_style))
        
        # Bullet points or regular text
        else:
            # Remove markdown formatting
            text = line.replace('**', '').replace('*', '').replace('_', '')
            if line.startswith('- '):
                text = '• ' + text[2:]
            elements.append(Paragraph(text, body_style))
        
        i += 1
    
    # Add footer
    elements.append(Spacer(1, 0.4*inch))
    elements.append(Paragraph(
        "Disclaimer: This analysis is for informational purposes only. Not financial advice.",
        styles['Normal']
    ))
    
    # Build PDF
    doc.build(elements)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    
    return pdf_bytes
