import io
import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph,
    Spacer, PageBreak, Image as RLImage, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus.frames import Frame
from reportlab.platypus.doctemplate import PageTemplate
from django.core.files.base import ContentFile


def generate_proforma_invoice_django(data):
    """
    Génère un PDF de facture proforma refactorisé avec le style du document Mediabox

    Args:
        data (dict): Dictionnaire contenant toutes les données de la facture

    Returns:
        ContentFile: Fichier PDF Django
    """

    buffer = io.BytesIO()

    # Créer le document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=30,
        leftMargin=30,
        topMargin=30,
        bottomMargin=80
    )

    styles = getSampleStyleSheet()
    story = []

    # ============ STYLES PERSONNALISÉS ============
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=14,
        textColor=colors.HexColor('#333333'),
        alignment=TA_LEFT,
        fontName='Helvetica-Bold',
        spaceAfter=3
    )

    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#666666'),
        alignment=TA_LEFT,
        fontName='Helvetica'
    )

    orange_header_style = ParagraphStyle(
        'OrangeHeader',
        parent=styles['Heading2'],
        fontSize=11,
        textColor=colors.white,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        spaceAfter=10,
        spaceBefore=15
    )

    body_style = ParagraphStyle(
        'BodyStyle',
        parent=styles['Normal'],
        fontSize=9,
        leading=11,
        alignment=TA_JUSTIFY
    )

    # ============ HEADER AVEC LOGO ET INFO ============
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # Logo Mediabox
    logo_mediabox_path = os.path.join(
        BASE_DIR.replace('starlink_app/modules/starlink_notification', ''),
        'static/images/logo_mediabox.png'
    )

    # Logos sociaux
    social_logo_path = os.path.join(
        BASE_DIR.replace('starlink_app/modules/starlink_notification', ''),
        'static/images/facebook_x_insta_link_logo.png'
    )

    # Créer le header
    header_elements = []

    # Ligne 1: Logo Mediabox + Title + Date/Ref + Social logos
    header_row_1 = []

    if os.path.exists(logo_mediabox_path):
        logo_img = RLImage(logo_mediabox_path, width=80, height=40)
        header_row_1.append(logo_img)
    else:
        header_row_1.append(Paragraph("MEDIABOX", title_style))

    # Titre et infos au centre
    center_content = [
        Paragraph(f"<b>Date :</b> {data['invoice_date']}", body_style),
        Paragraph(f"<b>Référence :</b> {data['invoice_number']}", body_style),
    ]

    # Logos sociaux à droite
    social_elements = []
    if os.path.exists(social_logo_path):
        social_img = RLImage(social_logo_path, width=100, height=20)
        social_elements.append(social_img)

    header_top_table = Table([header_row_1 + [center_content] + [social_elements]],
                             colWidths=[100, 250, 130])
    header_top_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
    ]))

    story.append(header_top_table)
    story.append(Spacer(1, 10))

    # Ligne orange de séparation
    story.append(Paragraph('<font color="#f58424">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</font>', body_style))
    story.append(Spacer(1, 10))

    # Titre du document
    story.append(Paragraph("<b>NOTE TECHNIQUE ET FINANCIÈRE</b>", title_style))
    story.append(Paragraph("<b>DÉPLOIEMENT DE KITS DE CONNECTIVITÉ</b>", title_style))
    story.append(Paragraph("B.P. 540, Boulevard du 1er Novembre, Bujumbura", subtitle_style))
    story.append(Spacer(1, 15))

    # ============ STRUCTURE DES COÛTS - TITRE ============
    story.append(Paragraph("<b style='color:#f58424'>I - Tableaux de soumission de l'offre</b>", title_style))
    story.append(Spacer(1, 10))

    # ============ TABLEAU DES ABONNEMENTS ============
    items_header = [
        [
            Paragraph('<b>N°</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Spécifications</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Qté</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Prix Unitaire HTVA<br/>(BIF)</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Prix Total HTVA (BIF)</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
        ]
    ]

    items_rows = []
    sous_total = 0.0
    numero_abonnement = 1

    for item in data['items']:
        prix_htva = parse_money(item['prix_htva'])
        sous_total += prix_htva

        items_rows.append([
            Paragraph(str(numero_abonnement), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
            Paragraph(str(item['type_abonnement']), ParagraphStyle('c', fontSize=8, alignment=TA_LEFT)),
            Paragraph(str(item['nb']), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
            Paragraph(format_money(parse_money(item['prix_bif'])), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
            Paragraph(format_money(prix_htva), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
        ])
        numero_abonnement += 1

    # Section "ABONNEMENT" avec fond orange
    items_rows.insert(0, [
        Paragraph('<b>ABONNEMENT</b>', ParagraphStyle('s', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
        '', '', '', ''
    ])

    # Calculs
    nombre_lignes = len(data['items'])
    taxe_ott = 100000.0 * nombre_lignes
    total_ht = sous_total
    tva = total_ht * 0.18
    total_ttc = total_ht + tva + taxe_ott

    # Ajout des lignes de totaux
    items_rows.append([
        Paragraph('<b>GRAND TOTAL HTVA</b>', ParagraphStyle('t', fontSize=8, alignment=TA_RIGHT)),
        '', '', '',
        Paragraph(f'<b>{format_money(total_ht)}</b>', ParagraphStyle('t', fontSize=8, alignment=TA_CENTER))
    ])

    items_rows.append([
        Paragraph('<b>TVA (18%)</b>', ParagraphStyle('t', fontSize=8, alignment=TA_RIGHT)),
        '', '', '',
        Paragraph(f'<b>{format_money(tva)}</b>', ParagraphStyle('t', fontSize=8, alignment=TA_CENTER))
    ])

    items_rows.append([
        Paragraph(f'<b>TAXE OTT ({nombre_lignes} ABONNEMENTS)</b>', ParagraphStyle('t', fontSize=8, alignment=TA_RIGHT)),
        '', '', '',
        Paragraph(f'<b>{format_money(taxe_ott)}</b>', ParagraphStyle('t', fontSize=8, alignment=TA_CENTER))
    ])

    items_rows.append([
        Paragraph('<b>GRAND TOTAL TTC</b>', ParagraphStyle('t', fontSize=8, alignment=TA_CENTER, textColor=colors.white)),
        '', '', '',
        Paragraph(f'<b>{format_money(total_ttc)}</b>', ParagraphStyle('t', fontSize=8, alignment=TA_CENTER, textColor=colors.white))
    ])

    items_data = items_header + items_rows
    items_table = Table(items_data, colWidths=[40, 180, 50, 90, 100])

    items_table.setStyle(TableStyle([
        # En-tête
        ('BACKGROUND', (0, 0), (-1, 0), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),

        # Section ABONNEMENT (orange)
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#f58424')),
        ('TEXTCOLOR', (0, 1), (-1, 1), colors.white),
        ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),
        ('SPAN', (0, 1), (-1, 1)),

        # Corps du tableau
        ('BACKGROUND', (0, 2), (-1, -5), colors.HexColor('#F5F5F5')),
        ('ALIGN', (0, 2), (-1, -5), 'CENTER'),
        ('FONTSIZE', (0, 2), (-1, -5), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BOTTOMPADDING', (0, 2), (-1, -5), 6),
        ('TOPPADDING', (0, 2), (-1, -5), 6),

        # Lignes de totaux
        ('BACKGROUND', (0, -4), (-1, -4), colors.HexColor('#CCCCCC')),
        ('BACKGROUND', (0, -3), (-1, -3), colors.HexColor('#CCCCCC')),
        ('BACKGROUND', (0, -2), (-1, -2), colors.HexColor('#CCCCCC')),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#333333')),
        ('TEXTCOLOR', (0, -1), (-1, -1), colors.white),
        ('FONTNAME', (0, -4), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, -4), (-1, -1), 8),
        ('SPAN', (0, -4), (3, -4)),
        ('SPAN', (0, -3), (3, -3)),
        ('SPAN', (0, -2), (3, -2)),
        ('SPAN', (0, -1), (3, -1)),
    ]))

    story.append(items_table)
    story.append(Spacer(1, 15))

    # ============ TABLEAU DES RECHARGES ============
    if data.get('liste_data_recharge') and len(data['liste_data_recharge']) > 0:
        story.append(Paragraph("<b style='color:#f58424'>II - Tableau des Recharges</b>", title_style))
        story.append(Spacer(1, 10))

        recharges_header = [[
            Paragraph('<b>N°</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Kit</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Qté</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
            Paragraph('<b>Total GB</b>', ParagraphStyle('h', fontSize=8, textColor=colors.white, alignment=TA_CENTER)),
        ]]

        recharges_rows = []
        numero_recharge = 1

        for recharge in data['liste_data_recharge']:
            if recharge and isinstance(recharge, dict):
                recharges_rows.append([
                    Paragraph(str(numero_recharge), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
                    Paragraph(str(recharge.get('site', '-')), ParagraphStyle('c', fontSize=8, alignment=TA_LEFT)),
                    Paragraph(str(recharge.get('count_OneTimePurchase', 0)), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
                    Paragraph(str(recharge.get('totalAmountGB_OneTimePurchase', 0)), ParagraphStyle('c', fontSize=8, alignment=TA_CENTER)),
                ])
                numero_recharge += 1

        recharges_data = recharges_header + recharges_rows
        recharges_table = Table(recharges_data, colWidths=[50, 180, 60, 80])

        recharges_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f58424')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('TOPPADDING', (0, 0), (-1, 0), 8),

            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#F5F5F5')),
            ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 6),
            ('TOPPADDING', (0, 1), (-1, -1), 6),
            ('ALIGN', (1, 1), (1, -1), 'LEFT'),
        ]))

        story.append(recharges_table)
        story.append(Spacer(1, 20))

    # ============ FOOTER ============
    footer_logo_path = os.path.join(
        BASE_DIR.replace('starlink_app/modules/starlink_notification', ''),
        'static/images/footer.png'
    )

    footer_table = Table([[
        Paragraph('<b>+257 76 162 000</b><br/>info@mediabox.bi<br/>www.mediabox.bi',
                 ParagraphStyle('f', fontSize=8)),
        Paragraph('64,Boulevard Mwezi Gisabo,<br/>O.Kiriri, Mukaza - Bujumbura, Burundi',
                 ParagraphStyle('f', fontSize=8, alignment=TA_CENTER)),
        Paragraph('MEDIABOX', ParagraphStyle('f', fontSize=10, fontName='Helvetica-Bold', alignment=TA_RIGHT))
    ]], colWidths=[150, 250, 100])

    footer_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))

    story.append(Spacer(1, 30))
    story.append(footer_table)

    # Build PDF
    doc.build(story)

    buffer.seek(0)
    filename = f"facture_proforma_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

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
