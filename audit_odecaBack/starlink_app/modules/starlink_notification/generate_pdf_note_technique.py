"""
Module de génération de NOTE TECHNIQUE ET FINANCIÈRE au format PDF
Suit exactement le modèle du document Mediabox avec logos et layout spécifique
"""
import io
import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph,
    Spacer, Image as RLImage
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from django.core.files.base import ContentFile


def generate_note_technique_pdf(data):
    """
    Génère une NOTE TECHNIQUE ET FINANCIÈRE au format PDF

    Args:
        data (dict): Dictionnaire contenant toutes les données

    Returns:
        ContentFile: Fichier PDF Django
    """

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=100,
        bottomMargin=80
    )

    styles = getSampleStyleSheet()
    story = []

    # ============ STYLES PERSONNALISÉS ============

    title_main_style = ParagraphStyle(
        'TitleMain',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#333333'),
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        spaceAfter=3,
        leading=18
    )

    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#333333'),
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        spaceAfter=3
    )

    address_style = ParagraphStyle(
        'Address',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#666666'),
        alignment=TA_CENTER,
        spaceAfter=15
    )

    section_title_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontSize=11,
        textColor=colors.white,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        leftIndent=10,
        spaceAfter=10,
        spaceBefore=15
    )

    orange_section_title_style = ParagraphStyle(
        'OrangeSectionTitle',
        parent=styles['Heading2'],
        fontSize=11,
        textColor=colors.HexColor('#f58424'),
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        spaceAfter=10,
        spaceBefore=15
    )

    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor('#333333')
    )

    # ============ HEADER AVEC LOGOS ============
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # Logo Mediabox (gauche)
    logo_mediabox_path = os.path.join(BASE_DIR, "img_syst", "mediabox_logo.png")

    # Logos sociaux (droite) - Facebook, X, Instagram, LinkedIn
    # Pour l'instant, on simule avec un espace vide
    # Vous devrez ajouter l'image sociale dans img_syst/social_logos.png

    header_row = []

    if os.path.exists(logo_mediabox_path):
        logo_img = RLImage(logo_mediabox_path, width=80, height=50)
        header_row.append(logo_img)
    else:
        header_row.append(Paragraph("<b>MEDIABOX</b>", title_main_style))

    # Date et Référence (centre)
    date_ref_content = [
        Paragraph(f"<b>Date : {data.get('invoice_date', '')}</b>",
                 ParagraphStyle('dr', fontSize=9, alignment=TA_RIGHT)),
        Paragraph(f"<b>Référence : {data.get('invoice_number', '')}</b>",
                 ParagraphStyle('dr', fontSize=9, alignment=TA_RIGHT)),
    ]

    # Espace pour logos sociaux (droite)
    social_logos = Paragraph("", styles['Normal'])  # Placeholder

    header_table = Table(
        [[header_row[0], date_ref_content, social_logos]],
        colWidths=[100, 300, 80]
    )
    header_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, 0), 'LEFT'),
        ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
        ('ALIGN', (2, 0), (2, 0), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))

    story.append(header_table)
    story.append(Spacer(1, 10))

    # Ligne orange de séparation
    orange_line = Table([['']], colWidths=[500])
    orange_line.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f58424')),
        ('LINEABOVE', (0, 0), (-1, -1), 3, colors.HexColor('#f58424')),
    ]))
    story.append(orange_line)
    story.append(Spacer(1, 15))

    # ============ TITRE PRINCIPAL ============
    story.append(Paragraph("<b>NOTE TECHNIQUE ET FINANCIÈRE</b>", title_main_style))
    story.append(Paragraph("<b>DÉPLOIEMENT DE KITS DE CONNECTIVITÉ</b>", subtitle_style))
    story.append(Paragraph("B.P. 540, Boulevard du 1er Novembre, Bujumbura", address_style))
    story.append(Spacer(1, 15))

    # ============ SECTION 1: CONTEXTE ============
    context_header = Table([["<b>1. CONTEXTE</b>"]], colWidths=[500])
    context_header.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.white),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(context_header)
    story.append(Spacer(1, 10))

    contexte_text = f"""
    Dans le cadre des différents projets de <b>{data.get('client_name', 'CLIENT')}</b>, au Burundi,
    le déploiement de kits de connectivité constitue une solution opérationnelle permettant d'assurer
    l'accès aux services numériques, facilite une communication interne administrative et favorise
    l'inclusion digitale, y compris dans les zones à faible couverture réseau.
    """
    story.append(Paragraph(contexte_text, body_style))
    story.append(Spacer(1, 10))

    # ============ SECTION 3: STRUCTURE DES COÛTS ============
    story.append(Spacer(1, 15))
    costs_header = Table([["<b>3. STRUCTURE DES COÛTS</b>"]], colWidths=[500])
    costs_header.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.white),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(costs_header)
    story.append(Spacer(1, 10))

    # Sous-titre orange
    story.append(Paragraph("<b>I - Tableaux de soumission de l'offre</b>",
                          orange_section_title_style))
    story.append(Spacer(1, 5))

    # ============ TABLEAU DES ABONNEMENTS ============
    items_header = [[
        Paragraph('<b>N°</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph('<b>Spécifications</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph('<b>Qté</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph('<b>Prix Unitaire HTVA<br/>(BIF)</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
        Paragraph('<b>Prix Total HTVA (BIF)</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
    ]]

    items_rows = []

    # Ligne ABONNEMENT avec fond orange
    items_rows.append([
        Paragraph('<b>ABONNEMENT</b>', ParagraphStyle('s', fontSize=10, textColor=colors.white, alignment=TA_CENTER)),
        '', '', '', ''
    ])

    # Calculs
    total_htva = 0.0
    numero = 1

    for item in data.get('items', []):
        prix_htva = parse_money(item.get('prix_htva', 0))
        total_htva += prix_htva

        items_rows.append([
            Paragraph(str(numero), ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
            Paragraph(str(item.get('type_abonnement', '')), ParagraphStyle('c', fontSize=9, alignment=TA_LEFT)),
            Paragraph(f"{item.get('nb', 0)} Kit{'s' if item.get('nb', 0) > 1 else ''}",
                     ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
            Paragraph(format_money(parse_money(item.get('prix_bif', 0))),
                     ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
            Paragraph(format_money(prix_htva), ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
        ])
        numero += 1

    # Calcul des totaux
    nombre_abonnements = len(data.get('items', []))
    tva = total_htva * 0.18
    taxe_ott = 100000.0 * nombre_abonnements
    total_ttc = total_htva + tva + taxe_ott

    # Lignes de totaux
    items_rows.append([
        Paragraph('<b>GRAND TOTAL HTVA</b>', ParagraphStyle('t', fontSize=9, alignment=TA_LEFT, fontName='Helvetica-Bold')),
        '', '', '',
        Paragraph(f'<b>{format_money(total_htva)}</b>', ParagraphStyle('t', fontSize=9, alignment=TA_CENTER, fontName='Helvetica-Bold'))
    ])

    items_rows.append([
        Paragraph('<b>TVA (18%)</b>', ParagraphStyle('t', fontSize=9, alignment=TA_LEFT, fontName='Helvetica-Bold')),
        '', '', '',
        Paragraph(f'<b>{format_money(tva)}</b>', ParagraphStyle('t', fontSize=9, alignment=TA_CENTER, fontName='Helvetica-Bold'))
    ])

    items_rows.append([
        Paragraph(f'<b>TAXE OTT ({nombre_abonnements} ABONNEMENT{"S" if nombre_abonnements > 1 else ""})</b>',
                 ParagraphStyle('t', fontSize=9, alignment=TA_LEFT, fontName='Helvetica-Bold')),
        '', '', '',
        Paragraph(f'<b>{format_money(taxe_ott)}</b>', ParagraphStyle('t', fontSize=9, alignment=TA_CENTER, fontName='Helvetica-Bold'))
    ])

    items_rows.append([
        Paragraph('<b>GRAND TOTAL TTC</b>', ParagraphStyle('t', fontSize=9, alignment=TA_LEFT, textColor=colors.white, fontName='Helvetica-Bold')),
        '', '', '',
        Paragraph(f'<b>{format_money(total_ttc)}</b>', ParagraphStyle('t', fontSize=9, alignment=TA_CENTER, textColor=colors.white, fontName='Helvetica-Bold'))
    ])

    items_data = items_header + items_rows
    items_table = Table(items_data, colWidths=[40, 200, 60, 90, 100])

    items_table.setStyle(TableStyle([
        # En-tête
        ('BACKGROUND', (0, 0), (-1, 0), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),

        # Ligne ABONNEMENT (orange)
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#f58424')),
        ('TEXTCOLOR', (0, 1), (-1, 1), colors.white),
        ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),
        ('SPAN', (0, 1), (-1, 1)),
        ('ALIGN', (0, 1), (-1, 1), 'CENTER'),

        # Corps du tableau (gris clair)
        ('BACKGROUND', (0, 2), (-1, -5), colors.HexColor('#F5F5F5')),
        ('ALIGN', (0, 2), (-1, -5), 'CENTER'),
        ('FONTSIZE', (0, 2), (-1, -5), 9),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BOTTOMPADDING', (0, 2), (-1, -5), 6),
        ('TOPPADDING', (0, 2), (-1, -5), 6),

        # Spécifications alignées à gauche
        ('ALIGN', (1, 2), (1, -5), 'LEFT'),

        # Lignes de totaux (gris)
        ('BACKGROUND', (0, -4), (-1, -4), colors.HexColor('#CCCCCC')),
        ('BACKGROUND', (0, -3), (-1, -3), colors.HexColor('#CCCCCC')),
        ('BACKGROUND', (0, -2), (-1, -2), colors.HexColor('#CCCCCC')),

        # Ligne GRAND TOTAL TTC (noir)
        ('BACKGROUND', (0, -1), (-1, -1), colors.black),
        ('TEXTCOLOR', (0, -1), (-1, -1), colors.white),
        ('FONTNAME', (0, -4), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, -4), (-1, -1), 9),

        # Spans pour les totaux
        ('SPAN', (0, -4), (3, -4)),
        ('SPAN', (0, -3), (3, -3)),
        ('SPAN', (0, -2), (3, -2)),
        ('SPAN', (0, -1), (3, -1)),
    ]))

    story.append(items_table)
    story.append(Spacer(1, 20))

    # ============ FOOTER ============
    footer_content = [
        [
            Paragraph('<b>+257 76 162 000</b><br/>info@mediabox.bi<br/>www.mediabox.bi',
                     ParagraphStyle('f', fontSize=8, textColor=colors.HexColor('#666666'))),
            Paragraph('64,Boulevard Mwezi Gisabo,<br/>O.Kiriri, Mukaza - Bujumbura, Burundi',
                     ParagraphStyle('f', fontSize=8, alignment=TA_CENTER, textColor=colors.HexColor('#666666'))),
            Paragraph('', styles['Normal'])  # Placeholder pour image ville
        ]
    ]

    footer_table = Table(footer_content, colWidths=[150, 250, 100])
    footer_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, 0), 'LEFT'),
        ('ALIGN', (1, 0), (1, 0), 'CENTER'),
        ('ALIGN', (2, 0), (2, 0), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))

    story.append(Spacer(1, 30))
    story.append(footer_table)

    # Build PDF
    doc.build(story)

    buffer.seek(0)
    filename = f"note_technique_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    return ContentFile(buffer.read(), name=filename)


def parse_money(value):
    """Convertit '1 000 000' ou '1,000,000' ou 1000000 en float"""
    try:
        return float(str(value).replace(' ', '').replace(',', ''))
    except (ValueError, TypeError):
        return 0.0


def format_money(value):
    """Formate 1000000 -> '1 000 000'"""
    return f"{value:,.0f}".replace(',', ' ')
