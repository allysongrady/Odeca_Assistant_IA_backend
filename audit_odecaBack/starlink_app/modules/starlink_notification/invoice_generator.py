
# full_code = '''"""
# invoice_generator.py
# Module complet de génération de factures proforma Mediabox
# Corrections apportées:
# - LongTable pour pagination correcte des articles
# - repeatRows=1 pour répéter l'en-tête sur chaque page
# - Toutes les cellules sont des Paragraph (pas de mélange str/Paragraph)
# - Tableau des totaux séparé du tableau des articles
# - Styles centralisés
# - Alignements verticaux uniformes (MIDDLE)
# - wordWrap sur tous les styles
# """

import io
import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    LongTable, Table, TableStyle, Paragraph, Spacer,
    PageBreak, SimpleDocTemplate, Image as RLImage
)

# ============================================================
# DÉTECTION DJANGO
# ============================================================
try:
    from django.core.files.base import ContentFile
    DJANGO_AVAILABLE = True
except ImportError:
    DJANGO_AVAILABLE = False
    ContentFile = None


# ============================================================
# STYLES CENTRALISÉS
# ============================================================

class InvoiceStyles:
    """Classe singleton pour centraliser tous les styles de la facture."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_styles()
        return cls._instance

    def _init_styles(self):
        self.styles = getSampleStyleSheet()

        # --- Header / Logo ---
        self.logo_style = ParagraphStyle(
            'LogoStyle',
            parent=self.styles['Normal'],
            fontSize=24,
            textColor=colors.white,
            alignment=TA_LEFT,
            leading=28,
            fontName='Helvetica-Bold'
        )

        self.tagline_style = ParagraphStyle(
            'TaglineStyle',
            parent=self.styles['Normal'],
            fontSize=11,
            textColor=colors.white,
            alignment=TA_LEFT,
        )

        # --- Titre facture ---
        self.title_style = ParagraphStyle(
            'TitleStyle',
            parent=self.styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#f58424'),
            alignment=TA_RIGHT,
            fontName='Helvetica-Bold',
            spaceAfter=5
        )

        self.invoice_number_style = ParagraphStyle(
            'InvoiceNumberStyle',
            parent=self.styles['Normal'],
            fontSize=14,
            textColor=colors.HexColor('#f58424'),
            alignment=TA_RIGHT,
            fontName='Helvetica-Bold'
        )

        self.date_style = ParagraphStyle(
            'DateStyle',
            parent=self.styles['Normal'],
            fontSize=12,
            textColor=colors.white,
            alignment=TA_RIGHT,
            fontName='Helvetica-Bold'
        )

        # --- Sections ---
        self.section_header_style = ParagraphStyle(
            'SectionHeader',
            parent=self.styles['Heading2'],
            fontSize=12,
            textColor=colors.HexColor('#f58424'),
            alignment=TA_LEFT,
            fontName='Helvetica-Bold',
            spaceAfter=10,
            spaceBefore=35
        )

        self.normal_style = ParagraphStyle(
            'NormalCustom',
            parent=self.styles['Normal'],
            fontSize=11,
            leading=12,
            alignment=TA_JUSTIFY
        )

        # --- Tableau: En-tête (fond noir) ---
        self.header_cell_style = ParagraphStyle(
            'HeaderCell',
            fontName='Helvetica-Bold',
            fontSize=9,
            textColor=colors.white,
            alignment=TA_CENTER,
            leading=12,
        )

        # --- Tableau: Cellules standards ---
        self.cell_style = ParagraphStyle(
            'Cell',
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_CENTER,
            leading=12,
            wordWrap='LTR',
        )

        # --- Tableau: Colonne Site (aligné à gauche) ---
        self.site_cell_style = ParagraphStyle(
            'SiteCell',
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_LEFT,
            leading=12,
            wordWrap='LTR',
        )

        # --- Tableau: Colonne Type abonnement ---
        self.type_cell_style = ParagraphStyle(
            'TypeCell',
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_LEFT,
            leading=12,
            wordWrap='LTR',
        )

        # --- Tableau: Montants (alignés à droite) ---
        self.amount_style = ParagraphStyle(
            'AmountCell',
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_RIGHT,
            leading=12,
            wordWrap='LTR',
        )

        self.amount_bold_style = ParagraphStyle(
            'AmountBold',
            fontName='Helvetica-Bold',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_RIGHT,
            leading=12,
            wordWrap='LTR',
        )

        # --- Tableau: Totaux (gris) ---
        self.total_style = ParagraphStyle(
            'TotalCell',
            fontName='Helvetica-Bold',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_CENTER,
            leading=12,
            wordWrap='LTR',
        )

        # --- Tableau: TOTAL TTC (orange) ---
        self.total_ttc_style = ParagraphStyle(
            'TotalTTC',
            fontName='Helvetica-Bold',
            fontSize=10,
            textColor=colors.white,
            alignment=TA_CENTER,
            leading=12,
            wordWrap='LTR',
        )

        # --- Recharges ---
        self.recharge_header_style = ParagraphStyle(
            'RechargeHeader',
            fontName='Helvetica-Bold',
            fontSize=9,
            textColor=colors.white,
            alignment=TA_CENTER,
            leading=12,
        )

        self.recharge_cell_style = ParagraphStyle(
            'RechargeCell',
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_CENTER,
            leading=12,
            wordWrap='LTR',
        )

        self.recharge_site_style = ParagraphStyle(
            'RechargeSite',
            fontName='Helvetica',
            fontSize=9,
            textColor=colors.black,
            alignment=TA_LEFT,
            leading=12,
            wordWrap='LTR',
        )


# ============================================================
# HELPERS
# ============================================================

def format_money(value):
    """Formate un nombre en format monétaire BIF avec espaces."""
    if value is None:
        return "0"
    try:
        return f"{float(value):,.0f}".replace(",", " ")
    except (ValueError, TypeError):
        return str(value)


def parse_money(value):
    """Parse une valeur monétaire en float."""
    if value is None:
        return 0.0
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


# ============================================================
# CONSTRUCTION DES SECTIONS
# ============================================================

def build_header(data, styles):
    """Construit l'en-tête avec logo et infos facture."""
    elements = []

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    logo_path = os.path.join(BASE_DIR, "img_syst", "mediabox_logo.png")

    logo_cell = ""
    if os.path.exists(logo_path):
        logo_img = RLImage(
            logo_path,
            width=150,
            height=80,
            kind="proportional"
        )
        logo_cell = Table([[logo_img]], colWidths=[120])
        logo_cell.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
            ('TOPPADDING', (0, 0), (-1, -1), 0),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
        ]))
    else:
        print("❌ logo introuvable :", logo_path)

    title = Paragraph("<b>FACTURE PROFORMA</b>", styles.title_style)
    invoice_num = Paragraph(data['invoice_number'], styles.invoice_number_style)
    date_text = Paragraph(f"<b>{data['invoice_date']}</b>", styles.date_style)

    header_table = Table(
        [[
            logo_cell,
            [title, invoice_num, Spacer(1, 10), date_text]
        ]],
        colWidths=[250, 250]
    )

    header_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
    ]))

    elements.append(Spacer(1, -130))
    elements.append(header_table)
    elements.append(Spacer(1, 20))

    return elements


def build_vendor_section(styles):
    """Construit la section identification du vendeur."""
    elements = []

    vendor_header = Paragraph('<b>IDENTIFICATION DU VENDEUR</b>', styles.section_header_style)
    elements.append(vendor_header)

    normal = styles.normal_style

    vendor_info = [
        [Paragraph('Raison sociale : <b>MEDIABOX BURUNDI S.A</b>', normal),
         Paragraph("Secteur d\\'activités : <b>Informatique</b>", normal)],
        [Paragraph('NIF : <b>4000631509</b>', normal),
         Paragraph('Centre Fiscal : <b>DGC</b>', normal)],
        [Paragraph('Registre de commerce : <b>N° 05887</b>', normal),
         Paragraph('<b>(+257) 76 126 000</b>', normal)],
        [Paragraph('Commune : <b>Mukaza</b>', normal),
         Paragraph('<b>64, Boulevard MWEZI GISABO</b>', normal)],
        [Paragraph('E-mail : <u><font color="blue">info@mediabox.bi</font></u> / <u><font color="blue">www.mediabox.bi</font></u>', normal), '']
    ]

    vendor_table = Table(vendor_info, colWidths=[250, 250])
    vendor_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))

    elements.append(vendor_table)
    elements.append(Spacer(1, 15))

    return elements


def build_client_section(data, styles):
    """Construit la section identification du client."""
    elements = []

    client_header = Paragraph('<b>IDENTIFICATION DU CLIENT</b>', styles.section_header_style)
    elements.append(client_header)

    normal = styles.normal_style

    client_info = [
        [Paragraph(f'Nom : <b>{data.get("client_name", "N/A")}</b>', normal), ''],
        [Paragraph(f'Personne de Contact : <b>{data.get("client_contact_person", "N/A")}</b>', normal), ''],
        [Paragraph(f'Téléphone : <b>{data.get("client_phone", "N/A")}</b>', normal), ''],
        [Paragraph(f'E-mail : <u><font color="blue">{data.get("client_email", "N/A")}</font></u>', normal), '']
    ]

    client_table = Table(client_info, colWidths=[250, 250])
    client_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))

    elements.append(client_table)
    elements.append(Spacer(1, 15))

    return elements


def build_items_table(data_items, styles):
    """
    Construit le tableau des articles avec LongTable pour pagination correcte.
    Retourne: (tableau, sous_total)
    """
    # --- EN-TÊTE ---
    header_row = [
        Paragraph('<b>Site</b>', styles.header_cell_style),
        Paragraph('<b>Type abonnement</b>', styles.header_cell_style),
        Paragraph('<b>Quantité</b>', styles.header_cell_style),
        Paragraph('<b>Prix Unitaire<br/>mensuel /<br/>BIF</b>', styles.header_cell_style),
        Paragraph('<b>Prix Total<br/>HTVA / BIF</b>', styles.header_cell_style),
        Paragraph('<b>TVA (18%)</b>', styles.header_cell_style),
        Paragraph('<b>TTC (BIF)</b>', styles.header_cell_style),
    ]

    # --- LIGNES D'ARTICLES ---
    items_rows = []
    sous_total = 0.0

    for item in data_items:
        prix_htva = parse_money(item.get('prix_htva', 0))
        prix_ttc = parse_money(item.get('prix_ttc', 0))
        sous_total += prix_ttc

        # ✅ TOUTES les cellules sont des Paragraph
        row = [
            Paragraph(str(item.get('site', '-')), styles.site_cell_style),
            Paragraph(str(item.get('type_abonnement', '-')), styles.type_cell_style),
            Paragraph(str(item.get('nb', 1)), styles.cell_style),
            Paragraph(format_money(parse_money(item.get('prix_bif', 0))), styles.amount_style),
            Paragraph(format_money(prix_htva), styles.amount_style),
            Paragraph(format_money(parse_money(item.get('prix_tva', 0))), styles.amount_style),
            Paragraph(format_money(prix_ttc), styles.amount_bold_style),
        ]
        items_rows.append(row)

    num_data_rows = len(items_rows)
    table_data = [header_row] + items_rows

    # --- LARGEURS DE COLONNES ---
    col_widths = [80, 110, 50, 65, 65, 65, 65]

    # --- LongTable AVEC repeatRows ---
    items_table = LongTable(
        table_data,
        colWidths=col_widths,
        repeatRows=1,  # ✅ Répète l'en-tête sur chaque page
    )

    # --- STYLE ---
    table_style = TableStyle([
        # En-tête: fond noir, texte blanc
        ('BACKGROUND', (0, 0), (-1, 0), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, 0), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),

        # Corps: fond gris clair
        ('BACKGROUND', (0, 1), (-1, num_data_rows), colors.HexColor('#E8E8E8')),
        ('TEXTCOLOR', (0, 1), (-1, num_data_rows), colors.black),
        ('ALIGN', (0, 1), (-1, num_data_rows), 'CENTER'),
        ('VALIGN', (0, 1), (-1, num_data_rows), 'MIDDLE'),
        ('FONTNAME', (0, 1), (-1, num_data_rows), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, num_data_rows), 9),
        ('BOTTOMPADDING', (0, 1), (-1, num_data_rows), 8),
        ('TOPPADDING', (0, 1), (-1, num_data_rows), 8),

        # Grille
        ('GRID', (0, 0), (-1, num_data_rows), 0.5, colors.grey),
        ('LINEBELOW', (0, 0), (-1, 0), 1, colors.black),
    ])

    items_table.setStyle(table_style)

    return items_table, sous_total


def build_totals_table(sous_total, nombre_articles, styles):
    """
    Construit un tableau SÉPARÉ pour les totaux.
    Évite les problèmes de coupure lors de la pagination.
    """
    taxe_ott = 100000.0 * nombre_articles
    total_ttc = sous_total + taxe_ott

    sous_total_fmt = format_money(sous_total)
    taxe_ott_fmt = format_money(taxe_ott)
    total_ttc_fmt = format_money(total_ttc)

    totals_data = [
        [
            Paragraph('<b>SOUS TOTAL</b>', styles.total_style),
            '', '', '', '', '',
            Paragraph(f'<b>{sous_total_fmt}</b>', styles.amount_bold_style),
        ],
        [
            Paragraph('<b>TAXE OTT</b>', styles.total_style),
            '', '', '', '', '',
            Paragraph(f'<b>{taxe_ott_fmt}</b>', styles.amount_bold_style),
        ],
        [
            Paragraph('<b>TOTAL TTC (BIF)</b>', styles.total_ttc_style),
            '', '', '', '', '',
            Paragraph(f'<b>{total_ttc_fmt}</b>', styles.total_ttc_style),
        ],
    ]

    col_widths = [80, 110, 50, 65, 65, 65, 65]

    totals_table = Table(totals_data, colWidths=col_widths)

    totals_style = TableStyle([
        # Ligne SOUS TOTAL: fond gris
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#CCCCCC')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
        ('ALIGN', (0, 0), (0, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, 0), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('SPAN', (0, 0), (5, 0)),

        # Ligne TAXE OTT: fond gris
        ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor('#CCCCCC')),
        ('TEXTCOLOR', (0, 1), (-1, 1), colors.black),
        ('ALIGN', (0, 1), (0, 1), 'CENTER'),
        ('VALIGN', (0, 1), (-1, 1), 'MIDDLE'),
        ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (-1, 1), 9),
        ('SPAN', (0, 1), (5, 1)),

        # Ligne TOTAL TTC: fond orange, texte blanc
        ('BACKGROUND', (0, 2), (-1, 2), colors.HexColor('#f58424')),
        ('TEXTCOLOR', (0, 2), (-1, 2), colors.white),
        ('ALIGN', (0, 2), (0, 2), 'CENTER'),
        ('VALIGN', (0, 2), (-1, 2), 'MIDDLE'),
        ('FONTNAME', (0, 2), (-1, 2), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 2), (-1, 2), 10),
        ('SPAN', (0, 2), (5, 2)),

        # Padding et grille
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('LINEBELOW', (0, 2), (-1, 2), 1.5, colors.HexColor('#f58424')),
    ])

    totals_table.setStyle(totals_style)

    return totals_table


def build_recharges_section(data, styles):
    """Construit la section des recharges si présentes."""
    elements = []

    # Vérifier s'il y a des recharges
    has_recharges = False
    if data.get('liste_data_recharge') and len(data['liste_data_recharge']) > 0:
        for recharge in data['liste_data_recharge']:
            if recharge and isinstance(recharge, dict):
                if recharge.get('count_OneTimePurchase', 0) > 0:
                    has_recharges = True
                    break

    if not has_recharges:
        return elements

    recharges_header_title = Paragraph('<b>TABLEAU DES RECHARGES</b>', styles.section_header_style)
    elements.append(recharges_header_title)
    elements.append(Spacer(1, 10))

    recharges_header = [[
        Paragraph('<b>N°</b>', styles.recharge_header_style),
        Paragraph('<b>Kit</b>', styles.recharge_header_style),
        Paragraph('<b>Qté</b>', styles.recharge_header_style),
        Paragraph('<b>Total GB</b>', styles.recharge_header_style),
    ]]

    recharges_rows = []
    numero_recharge = 1

    for recharge in data['liste_data_recharge']:
        if recharge and isinstance(recharge, dict):
            count = recharge.get('count_OneTimePurchase', 0)
            if count > 0:
                recharges_rows.append([
                    Paragraph(str(numero_recharge), styles.recharge_cell_style),
                    Paragraph(str(recharge.get('site', '-')), styles.recharge_site_style),
                    Paragraph(str(count), styles.recharge_cell_style),
                    Paragraph(str(recharge.get('totalAmountGB_OneTimePurchase', 0)), styles.recharge_cell_style),
                ])
                numero_recharge += 1

    recharges_data = recharges_header + recharges_rows
    recharges_table = Table(recharges_data, colWidths=[50, 250, 80, 100])

    recharges_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('VALIGN', (0, 0), (-1, 0), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        ('TOPPADDING', (0, 0), (-1, 0), 10),

        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#E8E8E8')),
        ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 1), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('ALIGN', (1, 1), (1, -1), 'LEFT'),
    ]))

    elements.append(recharges_table)
    elements.append(Spacer(1, 20))

    return elements


def build_conditions_section(data, styles):
    """Construit la section des conditions générales."""
    elements = []

    conditions_title = Paragraph('<b>Conditions Générales :</b>', styles.styles['Heading2'])
    elements.append(conditions_title)

    normal = styles.normal_style

    payment_text = f"""
    Paiement avant prestation des services.<br/>
    Validité de l\\'offre : <b>{data['payment_terms']['validity_days']}</b> à partir de <b>la date de l\\'émission de la facture</b>.<br/>
    Mode de paiement : {data['payment_terms']['payment_mode']} ouvert à la banque <b>{data['payment_terms']['bank']}</b> au nom de <b>{data['payment_terms']['beneficiary']}</b><br/>
    {data['payment_terms']['payment_proof']}
    """
    elements.append(Paragraph(payment_text, normal))

    important_note = Paragraph("<b>NOTE D\\'INFORMATION IMPORTANTE !!!!!</b>", styles.styles['Heading3'])
    elements.append(important_note)

    subscription_title = Paragraph("<b>Cycle d\\'abonnement et facturation :</b>", normal)
    elements.append(subscription_title)

    subscription_text = f"""
    L\\'abonnement Starlink est mensuel, avec un <b>cycle standard allant {data['subscription_info']['billing_cycle']}</b>.<br/><br/>
    Toute activation effective du service à une <b>{data['subscription_info']['activation_note']}</b> donne lieu à une <b>facturation au prorata</b>,
    couvrant uniquement les jours entre la date d\\'activation et le 13 du mois en cours.<br/><br/>
    À compter du mois suivant, le plein abonnement mensuel s\\'applique pour chaque cycle du 14 au 13.
    """
    elements.append(Paragraph(subscription_text, normal))

    bouquets_title = Paragraph("<b>Fonctionnement des bouquets Starlink Type Entreprise</b>", normal)
    elements.append(bouquets_title)

    bouquets_text = f"""
    • Les abonnements Starlink de type <b>Entreprise</b> comprennent un volume de données prioritaires spécialement conçu pour les entreprises
    et les utilisateurs à forte demande. Ces données prioritaires peuvent atteindre <b>{data['subscription_info']['data_volume']}</b>.
    Une fois ce volume épuisé, la connexion bascule vers une vitesse pouvant atteindre <b>{data['subscription_info']['speed_down']} en téléchargement
    et {data['subscription_info']['speed_up']} en téléversement</b>.<br/><br/>
    • Pour garantir une expérience optimale et éviter l\\'épuisement des données prioritaires avant la fin du cycle mensuel, nous vous recommandons
    d\\'optimiser votre usage en mettant en place un QoS (Quality of Service), en limitant l\\'accès à certains sites et applications à forte
    consommation de données, ou en restreignant les usages gourmands en bande passante de certains utilisateurs.
    """
    elements.append(Paragraph(bouquets_text, normal))

    return elements


def build_signature_section():
    """Construit la section signature avec deux tampons côte à côte."""
    elements = []

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    stamp_image_path = os.path.join(BASE_DIR, "img_syst", "singature.png")
    vraie_stamp_image_path = os.path.join(BASE_DIR, "img_syst", "vraie_signature.png")

    stamp_exists = os.path.exists(stamp_image_path)
    vraie_stamp_exists = os.path.exists(vraie_stamp_image_path)

    if not stamp_exists and not vraie_stamp_exists:
        print("❌ Aucune signature introuvable")
        return elements

    signature_cells = []

    if stamp_exists:
        stamp = RLImage(
            stamp_image_path,
            width=150,
            height=150,
            kind='proportional'
        )
        signature_cells.append(stamp)
    else:
        print("❌ Signature introuvable :", stamp_image_path)
        signature_cells.append("")

    signature_cells.append("")

    if vraie_stamp_exists:
        vraie_stamp = RLImage(
            vraie_stamp_image_path,
            width=150,
            height=150,
            kind='proportional'
        )
        signature_cells.append(vraie_stamp)
    else:
        print("❌ Vraie signature introuvable :", vraie_stamp_image_path)
        signature_cells.append("")

    stamp_table = Table(
        [signature_cells],
        colWidths=[200, 100, 200]
    )
    stamp_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'BOTTOM'),
        ('TOPPADDING', (0, 0), (-1, -1), 20),
    ]))

    elements.append(stamp_table)

    return elements


# ============================================================
# FONCTION PRINCIPALE
# ============================================================

def generate_proforma_invoice_django(data):
    """
    Génère une facture proforma au format PDF avec le design exact Mediabox.

    Args:
        data (dict): Dictionnaire contenant toutes les données de la facture.
            Attendus:
            - client_name, client_contact_person, client_phone, client_email
            - invoice_date, invoice_number
            - items: liste de dicts avec site, type_abonnement, nb, prix_bif, prix_htva, prix_tva, prix_ttc
            - liste_data_recharge: liste optionnelle de dicts avec site, count_OneTimePurchase, totalAmountGB_OneTimePurchase
            - payment_terms: dict avec validity_days, payment_mode, bank, beneficiary, payment_proof
            - subscription_info: dict avec billing_cycle, activation_note, data_volume, speed_down, speed_up

    Returns:
        ContentFile ou BytesIO: Fichier PDF prêt à être sauvegardé ou envoyé.
    """
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=170,
        bottomMargin=60,
    )

    # Initialiser les styles
    styles = InvoiceStyles()
    story = []

    # ============ HEADER ============
    story.extend(build_header(data, styles))

    # ============ VENDEUR ============
    story.extend(build_vendor_section(styles))

    # ============ CLIENT ============
    story.extend(build_client_section(data, styles))

    # ============ TABLEAU DES ARTICLES ============
    items = data.get('items', [])
    items_table, sous_total = build_items_table(items, styles)
    story.append(items_table)
    story.append(Spacer(1, 5))

    # ============ TABLEAU DES TOTAUX (SÉPARÉ) ============
    nombre_articles = len(items)
    totals_table = build_totals_table(sous_total, nombre_articles, styles)
    story.append(totals_table)
    story.append(Spacer(1, 15))

    # ============ RECHARGES ============
    story.extend(build_recharges_section(data, styles))

    # ============ CONDITIONS ============
    story.extend(build_conditions_section(data, styles))

    # ============ SIGNATURE ============
    story.extend(build_signature_section())

    # ============ GÉNÉRATION PDF ============
    doc.build(story)
    buffer.seek(0)

    filename = f"facture_proforma_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    if DJANGO_AVAILABLE and ContentFile:
        return ContentFile(buffer.read(), name=filename)
    else:
        return buffer
# '''

