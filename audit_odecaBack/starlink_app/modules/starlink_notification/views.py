from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import *
from .serialisers import *
from .filter import *
from starlink_app.modules.starlink_notification_request.models import starlink_notification_request
from starlink_app.modules.starlink_notification_request.serialisers import I_starlink_notification_requestSerializer
from other_modules.email_config import *
from .invoice_generator import generate_proforma_invoice_django

#=========================================================================
class starlink_notification_10_jr_avantAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification_10_jr_avant.objects.all()
    serializer_class= J_starlink_notification_10_jr_avantSerializer
    # serializer_class_write = I_starlink_notification_10_jr_avantSerializer
    filterset_class = starlink_notification_10_jr_avantFilter
    search_fields = []
    permit_list_expands = [
        'id_client',
        'id_client.type_client'
        ]

#==================================================================

#=========================================================================
class starlink_notification_5_jr_avantAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification_5_jr_avant.objects.all()
    serializer_class= J_starlink_notification_5_jr_avantSerializer
    # serializer_class_write = I_starlink_notification_5_jr_avantSerializer
    filterset_class = starlink_notification_5_jr_avantFilter
    search_fields = []
    permit_list_expands = ['id_client',
        'id_client.type_client']

#==================================================================

#=========================================================================
class starlink_notification_13_jr_apresAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification_13_jr_apres.objects.all()
    serializer_class= J_starlink_notification_13_jr_apresSerializer
    # serializer_class_write = I_starlink_notification_13_jr_apresSerializer
    filterset_class = starlink_notification_13_jr_apresFilter
    search_fields = []
    permit_list_expands = ['id_client',
        'id_client.type_client']

#==================================================================


import io
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from django.core.files.base import ContentFile
from datetime import datetime
from rest_framework.decorators import api_view

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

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
import requests



try:
    from django.core.files.base import ContentFile
    DJANGO_AVAILABLE = True
except ImportError:
    DJANGO_AVAILABLE = False
    ContentFile = None

def get_recharges(service_line, client,site):
    url = f"https://apps.mediabox.bi:8030/starlink/usage/?sl={service_line}"
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        results = data.get("content", {}).get("results", [])
        if not results:
            return {
                "client": client,
                "site": site,
                "RecurringPerBillingCycle": {},
                "OneTimePurchase": [],
                "totalAmountGB_OneTimePurchase": 0,
                "count_OneTimePurchase": 0,
            }

        billing_cycles = results[0].get("billingCycles", [])
        if not billing_cycles:
            return {
                "client": client,
                "site": site,
                "RecurringPerBillingCycle": {},
                "OneTimePurchase": [],
                "totalAmountGB_OneTimePurchase": 0,
                "count_OneTimePurchase": 0,
            }

        # Récupération du dernier cycle
        last_cycle = billing_cycles[-1]

        data_pool_usage = last_cycle.get("dataPoolUsage", [])
        if not data_pool_usage:
            return {
                "client": client,
                "site": site,
                "RecurringPerBillingCycle": {},
                "OneTimePurchase": [],
                "totalAmountGB_OneTimePurchase": 0,
                "count_OneTimePurchase": 0,
            }

        data_blocks = data_pool_usage[0].get("dataBlocks", [])

        recurring = {}
        one_time_purchases = []

        total_amount_gb = 0
        count_one_time_purchase = 0

        for block in data_blocks:
            block_type = block.get("dataBlockType")

            if block_type == "RecurringPerBillingCycle":
                recurring = {
                    "startDateUtc": block.get("startDateUtc"),
                    "expirationDateUtc": block.get("expirationDateUtc"),
                    "totalAmountGB": block.get("totalAmountGB", 0),
                    "consumedAmountGB": block.get("consumedAmountGB", 0),
                    "perBlockAmountGB": block.get("perBlockAmountGB", 0),
                }

            elif block_type == "OneTimePurchase":
                one_time_purchases.append({
                    "startDateUtc": block.get("startDateUtc"),
                    "expirationDateUtc": block.get("expirationDateUtc"),
                    "totalAmountGB": block.get("totalAmountGB", 0),
                    "consumedAmountGB": block.get("consumedAmountGB", 0),
                    "perBlockAmountGB": block.get("perBlockAmountGB", 0),
                })

                total_amount_gb += block.get("totalAmountGB", 0)
                count_one_time_purchase += 1

        return {
            "client": client,
            "site": site,
            "RecurringPerBillingCycle": recurring,
            "OneTimePurchase": one_time_purchases,
            "totalAmountGB_OneTimePurchase": total_amount_gb,
            "count_OneTimePurchase": count_one_time_purchase,
        }

    except Exception as e:
        return {
            "client": client,
            "error": str(e)
        }




class MediaboxInvoiceTemplate(SimpleDocTemplate):
    """Template personnalisé avec en-tête et pied de page Mediabox"""

    def __init__(self, *args, **kwargs):
        SimpleDocTemplate.__init__(self, *args, **kwargs)

    def build(self, flowables, onFirstPage=None, onLaterPages=None, canvasmaker=canvas.Canvas):
        """Override build pour ajouter header/footer personnalisés"""
        self._calc()
        frameT = Frame(
            self.leftMargin,
            self.bottomMargin,
            self.width,
            self.height,
            id='normal'
        )

        self.addPageTemplates([
            PageTemplate(id='First', frames=frameT, onPage=self.add_header_footer_first),
            PageTemplate(id='Later', frames=frameT, onPage=self.add_header_footer_later)
        ])

        SimpleDocTemplate.build(self, flowables, canvasmaker=canvasmaker)

    def add_header_footer_first(self, canvas, doc):
        """En-tête et pied de page pour la première page"""
        canvas.saveState()

        # Background gris foncé pour l'en-tête
        canvas.setFillColor(colors.HexColor("#333333"))
        canvas.rect(0, A4[1] - 150, A4[0], 150, fill=True, stroke=False)

        # Ligne orange sous l'en-tête
        canvas.setFillColor(colors.HexColor('#f58424'))
        canvas.rect(0, A4[1] - 155, A4[0], 8, fill=True, stroke=False)

        canvas.restoreState()

    def add_header_footer_later(self, canvas, doc):
        """En-tête et pied de page pour les pages suivantes"""
        canvas.saveState()

        # Pied de page avec informations de contact
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.HexColor('#3D3D3D'))

        footer_y = 30
        page_width = A4[0]

        # Email
        canvas.drawString(50, footer_y, '✉ info@mediabox.bi')

        # Website
        canvas.drawString(180, footer_y, '🌐 www.mediabox.bi')

        # Adresse
        canvas.drawString(310, footer_y, '📍 64,Boulevard de Mwezi Gisabo, Mukaza - Kiriri Bujumbura - Burundi')

        canvas.restoreState()


# Les fonctions parse_money, format_money et generate_proforma_invoice_django
# sont maintenant importées depuis generate_pdf_new.py (voir ligne 12)
# L'ancienne implémentation a été supprimée pour éviter les duplications

# ✅ Code nettoyé - Les fonctions dupliquées ont été supprimées
# generate_proforma_invoice_django, parse_money, format_money sont importées depuis generate_pdf_new.py

def parse_money(value):
    """Convertit '1 000 000' ou '1,000,000' ou 1000000 en float"""
    try:
        return float(str(value).replace(' ', '').replace(',', ''))
    except (ValueError, TypeError):
        return 0.0


def format_money(value):
    """
    Formate 1000000 -> '1 000 000'
    """
    return f"{value:,.0f}".replace(',', ' ')



# def generate_proforma_invoice_django(data):
#     """
#     Génère une facture proforma au format PDF avec le design exact Mediabox

#     Args:
#         data (dict): Dictionnaire contenant toutes les données de la facture

#     Returns:
#         ContentFile: Fichier Django prêt à être sauvegardé (ou BytesIO si Django non disponible)
#     """

#     buffer = io.BytesIO()
#     doc = MediaboxInvoiceTemplate(
#         buffer,
#         pagesize=A4,
#         rightMargin=40,
#         leftMargin=40,
#         topMargin=170,  # Plus d'espace pour le header avec background
#         bottomMargin=60
#     )

#     # ============ STYLES ============
#     styles = getSampleStyleSheet()

#     # Style pour le logo/titre (blanc sur fond gris)
#     logo_style = ParagraphStyle(
#         'LogoStyle',
#         parent=styles['Normal'],
#         fontSize=24,
#         textColor=colors.white,
#         alignment=TA_LEFT,
#         leading=28,
#         fontName='Helvetica-Bold'
#     )

#     tagline_style = ParagraphStyle(
#         'TaglineStyle',
#         parent=styles['Normal'],
#         fontSize=11,
#         textColor=colors.white,
#         alignment=TA_LEFT,
#     )

#     # Style pour "FACTURE PROFORMA" (orange)
#     title_style = ParagraphStyle(
#         'TitleStyle',
#         parent=styles['Heading1'],
#         fontSize=18,
#         textColor=colors.HexColor('#f58424'),
#         alignment=TA_RIGHT,
#         fontName='Helvetica-Bold',
#         spaceAfter=5
#     )

#     # Style pour le numéro de facture (orange)
#     invoice_number_style = ParagraphStyle(
#         'InvoiceNumberStyle',
#         parent=styles['Normal'],
#         fontSize=14,
#         textColor=colors.HexColor('#f58424'),
#         alignment=TA_RIGHT,
#         fontName='Helvetica-Bold'
#     )

#     # Style pour la date (blanc)
#     date_style = ParagraphStyle(
#         'DateStyle',
#         parent=styles['Normal'],
#         fontSize=12,
#         textColor=colors.white,
#         alignment=TA_RIGHT,
#         fontName='Helvetica-Bold'
#     )

#     # Style pour les en-têtes de section (orange, pas de background)
#     section_header_style = ParagraphStyle(
#         'SectionHeader',
#         parent=styles['Heading2'],
#         fontSize=12,
#         textColor=colors.HexColor('#f58424'),
#         alignment=TA_LEFT,
#         fontName='Helvetica-Bold',
#         spaceAfter=10,
#         spaceBefore=35
#     )

#     normal_style = ParagraphStyle(
#         'NormalCustom',
#         parent=styles['Normal'],
#         fontSize=11,
#         leading=12,
#         alignment=TA_JUSTIFY
#     )


#     story = []

#     # ============ EN-TÊTE AVEC BACKGROUND GRIS ============
#     # On utilise un tableau pour positionner le logo et les infos
#     header_content = []

#      # ================= HEADER =================

#     BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#     logo_path = os.path.join(BASE_DIR, "img_syst", "mediabox_logo.png")

#     logo_cell = ""
#     if os.path.exists(logo_path):
#         logo_img = RLImage(
#             logo_path,
#             width=150,
#             height=80,
#             kind="proportional"
#         )
#         logo_cell = Table([[logo_img]], colWidths=[120])
#         logo_cell.setStyle(TableStyle([
#             ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
#             ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#             ('LEFTPADDING', (0, 0), (-1, -1), 0),
#             ('RIGHTPADDING', (0, 0), (-1, -1), 0),
#             ('TOPPADDING', (0, 0), (-1, -1), 0),
#             ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
#         ]))
#     else:
#         print("❌ logo introuvable :", logo_path)

#     title = Paragraph("<b>FACTURE PROFORMA</b>", title_style)
#     invoice_num = Paragraph(data['invoice_number'], invoice_number_style)
#     date_text = Paragraph(f"<b>{data['invoice_date']}</b>", date_style)

#     header_table = Table(
#         [[
#             logo_cell,
#             [title, invoice_num, Spacer(1, 10), date_text]
#         ]],
#         colWidths=[250, 250]
#     )

#     header_table.setStyle(TableStyle([
#         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#         ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
#         ('TOPPADDING', (0, 0), (-1, -1), 0),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
#     ]))

#     story.append(Spacer(1, -130))
#     story.append(header_table)
#     story.append(Spacer(1, 20))

#     # ============ IDENTIFICATION DU VENDEUR ============
#     vendor_header = Paragraph('<b>IDENTIFICATION DU VENDEUR</b>', section_header_style)
#     story.append(vendor_header)

#     bold_style = ParagraphStyle(
#     name='BoldStyle',
#     fontName='Helvetica-Bold',
#     fontSize=14,
#     textColor=colors.black,
# )

#     # Données
#     vendor_info = [
#         [Paragraph('Raison sociale : <b>MEDIABOX BURUNDI S.A</b>', normal_style), Paragraph('Secteur d\'activités : <b>Informatique</b>', normal_style)],
#         [Paragraph('NIF : <b>4000631509</b>', normal_style), Paragraph('Centre Fiscal : <b>DGC</b>', normal_style)],
#         [Paragraph('Registre de commerce : <b>N° 05887</b>', normal_style), Paragraph('<b>(+257) 76 126 000</b>', normal_style)],
#         [Paragraph('Commune : <b>Mukaza</b>', normal_style), Paragraph('<b>64, Boulevard MWEZI GISABO</b>', normal_style)],
#         [Paragraph('E-mail : <u><font color="blue">info@mediabox.bi</font></u> / <u><font color="blue">www.mediabox.bi</font></u>', normal_style), '']
#     ]

#     vendor_table = Table(vendor_info, colWidths=[250, 250])
#     vendor_table.setStyle(TableStyle([
#         ('FONTSIZE', (0, 0), (-1, -1), 9),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
#         ('TOPPADDING', (0, 0), (-1, -1), 3),
#     ]))
#     story.append(vendor_table)
#     story.append(Spacer(1, 15))

#     # ============ IDENTIFICATION DU CLIENT ============
#     client_header = Paragraph('<b>IDENTIFICATION DU CLIENT</b>', section_header_style)
#     story.append(client_header)

#     # Créer le tableau des informations client
#     client_info = [
#         [Paragraph(f'Nom : <b>{data["client_name"]}</b>', normal_style), ''],
#         [Paragraph(f'Personne de Contact : <b>{data["client_contact_person"]}</b>', normal_style), ''],
#         # [Paragraph(f'NIF : <b>{data["client_nif"]}</b>', normal_style), ''],
#         # [Paragraph(f'Adresse : <b>{data["client_address"]}</b>', normal_style), ''],
#         [Paragraph(f'Téléphone : <b>{data["client_phone"]}</b>', normal_style), ''],
#         # [Paragraph(f'Code client : <b>{data["client_code"]}</b>', normal_style), ''],
#         [Paragraph(f'E-mail : <u><font color="blue">{data["client_email"]}</font></u>', normal_style), '']
#     ]

#     client_table = Table(client_info, colWidths=[250, 250])
#     client_table.setStyle(TableStyle([
#         ('FONTSIZE', (0, 0), (-1, -1), 9),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
#         ('TOPPADDING', (0, 0), (-1, -1), 3),
#     ]))
#     story.append(client_table)
#     story.append(Spacer(1, 15))

#     # ============ TABLEAU DES ARTICLES (AVEC FOND NOIR) ============
#     items_header = [
#         [
#             Paragraph('<b>Site</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),  # ← nouveau
#             Paragraph('<b>Type abonnement</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Quantité</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Prix Unitaire<br/>mensuel /<br/>BIF</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Prix Total<br/>HTVA / BIF</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>TVA (18%)</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>TTC (BIF)</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER))
#         ]
#     ]

#     #Pour la facture ? La tax ott n’a pas de formule c’est 100 milles forfaitaires et
#     # pour le sous total tvac on additionne les totaux des prix tvac
#     #Pour le sous total ttc on additionne le sous total tvac et la tax ott

#     items_rows = []

#     sous_total = 0.0
#     nombre_lignes = len(data['items'])   # ← nombre d'abonnements
#     taxe_ott = 100000.0 * nombre_lignes

#     for item in data['items']:
#         prix_htva = parse_money(item['prix_htva'])
#         prix_ttc = parse_money(item['prix_ttc'])
#         sous_total += prix_ttc

#         # ✅ APRÈS : Paragraph avec wrapping automatique
#         cell_style = ParagraphStyle('cell', fontSize=9, alignment=TA_LEFT, wordWrap='LTR')

#         items_rows.append([
#             # item['site'],
#             Paragraph(str(item.get('site', '-')), cell_style),
#             item['type_abonnement'],
#             item['nb'],
#             format_money(parse_money(item['prix_bif'])),
#             format_money(prix_htva),
#             format_money(parse_money(item['prix_tva'])),
#             format_money(parse_money(item['prix_ttc']))
#         ])

#     total_ttc = sous_total + taxe_ott

#     # Formatage pour affichage
#     sous_total_formatted = format_money(sous_total)
#     taxe_ott_formatted = format_money(taxe_ott)
#     total_ttc_formatted = format_money(total_ttc)

#     # Styles (meilleure pratique)
#     total_style = ParagraphStyle(
#         'total',
#         fontSize=9,
#         alignment=TA_CENTER
#     )

#     total_style_bold = ParagraphStyle(
#         'total_bold',
#         fontSize=10,
#         textColor=colors.white,
#         fontName='Helvetica-Bold',
#         alignment=TA_CENTER
#     )

#     # Lignes de totaux
#     items_rows.append([
#         Paragraph('<b>SOUS TOTAL</b>', total_style),
#         '', '', '', '', '',
#         Paragraph(f'<b>{sous_total_formatted}</b>', total_style)
#     ])

#     items_rows.append([
#         Paragraph('<b>TAXE OTT</b>', total_style),
#         '', '', '', '', '',
#         Paragraph(f'<b>{taxe_ott_formatted}</b>', total_style)
#     ])

#     items_rows.append([
#         Paragraph('<b>TOTAL TTC (BIF)</b>', total_style_bold),
#         '', '', '', '', '',
#         Paragraph(f'<b>{total_ttc_formatted}</b>', total_style_bold)
#     ])


#     items_data = items_header + items_rows

#     # Calculer le nombre de lignes de données (sans l'en-tête et les 3 lignes de totaux)
#     num_data_rows = len(items_rows) - 3

#     items_table = Table(items_data, colWidths=[100, 100, 60, 70, 70, 70, 60])
#     items_table.setStyle(TableStyle([
#         # En-tête (fond noir, texte blanc)
#         ('BACKGROUND', (0, 0), (-1, 0), colors.black),
#         ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
#         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
#         ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
#         ('FONTSIZE', (0, 0), (-1, 0), 9),
#         ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
#         ('TOPPADDING', (0, 0), (-1, 0), 10),

#         # Corps du tableau (fond gris clair) - lignes de données seulement
#         ('BACKGROUND', (0, 1), (-1, num_data_rows), colors.HexColor('#E8E8E8')),
#         ('FONTSIZE', (0, 1), (-1, num_data_rows), 9),
#         ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('GRID', (0, 0), (-1, num_data_rows), 0.5, colors.grey),
#         ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
#         ('TOPPADDING', (0, 1), (-1, -1), 8),

#         # Lignes de totaux (fond gris)
#         ('BACKGROUND', (0, -3), (-1, -3), colors.HexColor('#CCCCCC')),
#         ('BACKGROUND', (0, -2), (-1, -2), colors.HexColor('#CCCCCC')),
#         ('FONTNAME', (0, -3), (-1, -2), 'Helvetica-Bold'),

#         # Ligne TOTAL TTC (fond orange, texte blanc)
#         ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#f58424')),
#         ('TEXTCOLOR', (0, -1), (-1, -1), colors.white),
#         ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
#         ('FONTSIZE', (0, -1), (-1, -1), 10),

#         # Spans pour les totaux
#         ('SPAN', (0, -3), (5, -3)),
#         ('SPAN', (0, -2), (5, -2)),
#         ('SPAN', (0, -1), (5, -1)),

#         # Grille pour toutes les lignes
#         ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
#     ]))

#     story.append(items_table)
#     # story.append(PageBreak())
#     story.append(Spacer(1, 15))

#     # ============ TABLEAU DES RECHARGES ============
#     # Vérifier s'il y a au moins une recharge avec count_OneTimePurchase > 0
#     has_recharges = False
#     if data.get('liste_data_recharge') and len(data['liste_data_recharge']) > 0:
#         for recharge in data['liste_data_recharge']:
#             if recharge and isinstance(recharge, dict):
#                 if recharge.get('count_OneTimePurchase', 0) > 0:
#                     has_recharges = True
#                     break

#     if has_recharges:
#         recharges_header_title = Paragraph('<b>TABLEAU DES RECHARGES</b>', section_header_style)
#         story.append(recharges_header_title)
#         story.append(Spacer(1, 10))

#         recharges_header = [[
#             Paragraph('<b>N°</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Kit</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Qté</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Total GB</b>', ParagraphStyle('h', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#         ]]

#         recharges_rows = []
#         numero_recharge = 1

#         for recharge in data['liste_data_recharge']:
#             if recharge and isinstance(recharge, dict):
#                 count = recharge.get('count_OneTimePurchase', 0)
#                 # N'afficher que les sites avec des recharges
#                 if count > 0:
#                     recharges_rows.append([
#                         Paragraph(str(numero_recharge), ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
#                         Paragraph(str(recharge.get('site', '-')), ParagraphStyle('c', fontSize=9, alignment=TA_LEFT)),
#                         Paragraph(str(count), ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
#                         Paragraph(str(recharge.get('totalAmountGB_OneTimePurchase', 0)), ParagraphStyle('c', fontSize=9, alignment=TA_CENTER)),
#                     ])
#                     numero_recharge += 1

#         recharges_data = recharges_header + recharges_rows
#         recharges_table = Table(recharges_data, colWidths=[50, 250, 80, 100])

#         recharges_table.setStyle(TableStyle([
#             ('BACKGROUND', (0, 0), (-1, 0), colors.black),
#             ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
#             ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
#             ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
#             ('FONTSIZE', (0, 0), (-1, 0), 9),
#             ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
#             ('TOPPADDING', (0, 0), (-1, 0), 10),

#             ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#E8E8E8')),
#             ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
#             ('FONTSIZE', (0, 1), (-1, -1), 9),
#             ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#             ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
#             ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
#             ('TOPPADDING', (0, 1), (-1, -1), 8),
#             ('ALIGN', (1, 1), (1, -1), 'LEFT'),
#         ]))

#         story.append(recharges_table)
#         story.append(Spacer(1, 20))

#     # ============ PAGE 2: CONDITIONS GÉNÉRALES ============
#     conditions_title = Paragraph('<b>Conditions Générales :</b>', styles['Heading2'])
#     story.append(conditions_title)
#     # story.append(Spacer(1, 10))

#     payment_text = f"""
#     Paiement avant prestation des services.<br/>
#     Validité de l'offre : <b>{data['payment_terms']['validity_days']}</b> à partir de <b>la date de l'émission de la facture</b>.<br/>
#     Mode de paiement : {data['payment_terms']['payment_mode']} ouvert à la banque <b>{data['payment_terms']['bank']}</b> au nom de <b>{data['payment_terms']['beneficiary']}</b><br/>
#     {data['payment_terms']['payment_proof']}
#     """
#     story.append(Paragraph(payment_text, normal_style))
#     # story.append(Spacer(1, 15))

#     important_note = Paragraph('<b>NOTE D\'INFORMATION IMPORTANTE !!!!!</b>', styles['Heading3'])
#     story.append(important_note)
#     # story.append(Spacer(1, 10))

#     subscription_title = Paragraph('<b>Cycle d\'abonnement et facturation :</b>', normal_style)
#     story.append(subscription_title)
#     # story.append(Spacer(1, 5))

#     subscription_text = f"""
#     L'abonnement Starlink est mensuel, avec un <b>cycle standard allant {data['subscription_info']['billing_cycle']}</b>.<br/><br/>
#     Toute activation effective du service à une <b>{data['subscription_info']['activation_note']}</b> donne lieu à une <b>facturation au prorata</b>,
#     couvrant uniquement les jours entre la date d'activation et le 13 du mois en cours.<br/><br/>
#     À compter du mois suivant, le plein abonnement mensuel s'applique pour chaque cycle du 14 au 13.
#     """
#     story.append(Paragraph(subscription_text, normal_style))
#     # story.append(Spacer(1, 15))

#     bouquets_title = Paragraph('<b>Fonctionnement des bouquets Starlink Type Entreprise</b>', normal_style)
#     story.append(bouquets_title)
#     # story.append(Spacer(1, 5))

#     bouquets_text = f"""
#     • Les abonnements Starlink de type <b>Entreprise</b> comprennent un volume de données prioritaires spécialement conçu pour les entreprises
#     et les utilisateurs à forte demande. Ces données prioritaires peuvent atteindre <b>{data['subscription_info']['data_volume']}</b>.
#     Une fois ce volume épuisé, la connexion bascule vers une vitesse pouvant atteindre <b>{data['subscription_info']['speed_down']} en téléchargement
#     et {data['subscription_info']['speed_up']} en téléversement</b>.<br/><br/>
#     • Pour garantir une expérience optimale et éviter l'épuisement des données prioritaires avant la fin du cycle mensuel, nous vous recommandons
#     d'optimiser votre usage en mettant en place un QoS (Quality of Service), en limitant l'accès à certains sites et applications à forte
#     consommation de données, ou en restreignant les usages gourmands en bande passante de certains utilisateurs.
#     """
#     story.append(Paragraph(bouquets_text, normal_style))
#     # story.append(Spacer(1, 50))

#     #================SIGNATURE-----------------------
#     BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#     stamp_image_path = os.path.join(
#         BASE_DIR,
#         "img_syst",
#         "singature.png"
#     )


#     stamp_table = None
#     if os.path.exists(stamp_image_path):
#         stamp = RLImage(
#             stamp_image_path,
#             width=150,
#             height=150,
#             kind='proportional'
#         )

#         stamp_table = Table([[stamp]], colWidths=[500])
#         stamp_table.setStyle(TableStyle([
#             ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
#             ('VALIGN', (0, 0), (-1, -1), 'BOTTOM'),
#             ('TOPPADDING', (0, 0), (-1, -1), 20),
#         ]))

#         story.append(stamp_table)
#     else:
#         print("❌ Signature introuvable :", stamp_image_path)



#     # Construire le PDF
#     doc.build(story)

#     buffer.seek(0)

#     # Créer un nom de fichier unique
#     filename = f"facture_proforma_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

#     # Retourner un ContentFile Django si disponible, sinon BytesIO
#     if DJANGO_AVAILABLE and ContentFile:
#         return ContentFile(buffer.read(), name=filename)
#     else:
#         return buffer

#=====================================
# def generate_proforma_invoice_django(data):
#     """
#     Génère une facture proforma au format PDF avec le design exact Mediabox
#     """

#     buffer = io.BytesIO()
#     doc = MediaboxInvoiceTemplate(
#         buffer,
#         pagesize=A4,
#         rightMargin=40,
#         leftMargin=40,
#         topMargin=170,
#         bottomMargin=60
#     )

#     # ============ STYLES ============
#     styles = getSampleStyleSheet()

#     logo_style = ParagraphStyle(
#         'LogoStyle',
#         parent=styles['Normal'],
#         fontSize=24,
#         textColor=colors.white,
#         alignment=TA_LEFT,
#         fontName='Helvetica-Bold'
#     )

#     tagline_style = ParagraphStyle(
#         'TaglineStyle',
#         parent=styles['Normal'],
#         fontSize=11,
#         textColor=colors.white,
#         alignment=TA_LEFT,
#     )

#     title_style = ParagraphStyle(
#         'TitleStyle',
#         parent=styles['Heading1'],
#         fontSize=18,
#         textColor=colors.HexColor('#f58424'),
#         alignment=TA_RIGHT,
#         fontName='Helvetica-Bold',
#     )

#     invoice_number_style = ParagraphStyle(
#         'InvoiceNumberStyle',
#         parent=styles['Normal'],
#         fontSize=14,
#         textColor=colors.HexColor('#f58424'),
#         alignment=TA_RIGHT,
#         fontName='Helvetica-Bold'
#     )

#     date_style = ParagraphStyle(
#         'DateStyle',
#         parent=styles['Normal'],
#         fontSize=12,
#         textColor=colors.white,
#         alignment=TA_RIGHT,
#         fontName='Helvetica-Bold'
#     )

#     section_header_style = ParagraphStyle(
#         'SectionHeader',
#         parent=styles['Heading2'],
#         fontSize=12,
#         textColor=colors.HexColor('#f58424'),
#         fontName='Helvetica-Bold',
#         spaceAfter=10,
#         spaceBefore=35
#     )

#     normal_style = ParagraphStyle(
#         'NormalCustom',
#         parent=styles['Normal'],
#         fontSize=11,
#         leading=12
#     )

#     story = []

#     # ================= HEADER =================

#     BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#     logo_path = os.path.join(BASE_DIR, "img_syst", "mediabox_logo.png")

#     logo_cell = ""
#     if os.path.exists(logo_path):
#         logo_img = RLImage(
#             logo_path,
#             width=150,
#             height=80,
#             kind="proportional"
#         )
#         logo_cell = Table([[logo_img]], colWidths=[120])
#         logo_cell.setStyle(TableStyle([
#             ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
#             ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#             ('LEFTPADDING', (0, 0), (-1, -1), 0),
#             ('RIGHTPADDING', (0, 0), (-1, -1), 0),
#             ('TOPPADDING', (0, 0), (-1, -1), 0),
#             ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
#         ]))
#     else:
#         print("❌ logo introuvable :", logo_path)

#     title = Paragraph("<b>FACTURE PROFORMA</b>", title_style)
#     invoice_num = Paragraph("MBX 23/01-03/2026", invoice_number_style)
#     date_text = Paragraph(f"<b>{data['invoice_date']}</b>", date_style)

#     header_table = Table(
#         [[
#             logo_cell,
#             [title, invoice_num, Spacer(1, 10), date_text]
#         ]],
#         colWidths=[250, 250]
#     )

#     header_table.setStyle(TableStyle([
#         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#         ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
#         ('TOPPADDING', (0, 0), (-1, -1), 0),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
#     ]))

#     story.append(Spacer(1, -130))
#     story.append(header_table)
#     story.append(Spacer(1, 20))

#     # ================= IDENTIFICATION DU VENDEUR =================
#     story.append(Paragraph("<b>IDENTIFICATION DU VENDEUR</b>", section_header_style))

#     vendor_info = [
#         [Paragraph('Raison sociale : <b>MEDIABOX BURUNDI S.A</b>', normal_style),
#          Paragraph("Secteur d'activités : <b>Informatique</b>", normal_style)],
#         [Paragraph('NIF : <b>4000631509</b>', normal_style),
#          Paragraph('Centre Fiscal : <b>DGC</b>', normal_style)],
#         [Paragraph('Registre de commerce : <b>N° 05887</b>', normal_style),
#          Paragraph('<b>(+257) 76 126 000</b>', normal_style)],
#         [Paragraph('Commune : <b>Mukaza</b>', normal_style),
#          Paragraph('<b>64, Boulevard MWEZIGISABO</b>', normal_style)],
#         [Paragraph('E-mail : <u><font color="blue">info@mediabox.bi</font></u>', normal_style), '']
#     ]

#     vendor_table = Table(vendor_info, colWidths=[250, 250])
#     vendor_table.setStyle(TableStyle([
#         ('FONTSIZE', (0, 0), (-1, -1), 9),
#         ('TOPPADDING', (0, 0), (-1, -1), 3),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
#     ]))
#     story.append(vendor_table)
#     story.append(Spacer(1, 15))

#     # ================= SIGNATURE =================
#     signature_path = os.path.join(BASE_DIR, "img_syst", "singature.png")
#     if os.path.exists(signature_path):
#         sign = RLImage(signature_path, width=120, height=60, kind='proportional')
#         sign_table = Table([[sign]], colWidths=[500])
#         sign_table.setStyle(TableStyle([
#             ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
#             ('TOPPADDING', (0, 0), (-1, -1), 20),
#         ]))
#         story.append(sign_table)
#     else:
#         print("❌ Signature introuvable :", signature_path)

#     # ================= BUILD =================
#     doc.build(story)
#     buffer.seek(0)

#     filename = f"facture_proforma_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

#     if DJANGO_AVAILABLE and ContentFile:
#         return ContentFile(buffer.read(), name=filename)
#     return buffer

#=====================================



# # ============ EXEMPLE D'UTILISATION DANS UNE VUE DJANGO ============

# #=================================================================================================
#=================================================================================================
from django.db import connection


def get_client_articles(echeance_id,client_id):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                scka.client_id,
                scka.code_client,
                scka.site,
                ssta.description AS type_abonnement,
                COUNT(*) AS nb,
                SUM(ssta.prix_bif)  AS prix_bif,
                SUM(ssta.prix_htva) AS prix_htva,
                SUM(ssta.tva)       AS prix_tva,
                SUM(ssta.prix_ttc)  AS prix_ttc
            FROM starlink.starlink_client_kit_abonnement scka
            JOIN starlink.starlink_type_abonnement ssta
            ON ssta.id = scka.type_abonnement_id
            WHERE NOT EXISTS (
                SELECT 1
                FROM starlink.starlink_abonnement_paiement p
                WHERE p.client_kit_abonnement_id = scka.id
                AND p.echeance_id = %s
                AND EXTRACT(YEAR FROM p.date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE)
            )
            AND scka.client_id = %s
            GROUP BY
                ssta.description, scka.code_client, scka.client_id,scka.site
            ORDER BY scka.client_id ASC;
        """, [echeance_id,client_id])

        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

    return [
        dict(zip(columns, row))
        for row in rows
    ]
#------------------------------------------------------
def get_client_a_notifier(echeance_id):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT DISTINCT
                    c.id,
                    trim(c.email) AS email,
                    c.telephone,
                    c.nom AS client_name,
                    c.code_new AS code,
                    a.id AS abonnement_id,
                    sat.prix_ttc AS montant,
                    a.site,
                    a.service_line AS sl
                FROM starlink.starlink_client c
                JOIN starlink.starlink_client_kit_abonnement a
                    ON a.client_id = c.id
                JOIN starlink.starlink_type_abonnement sat
                    ON sat.id = a.type_abonnement_id
                WHERE a.statut = 1
                AND NOT EXISTS (
                    SELECT 1
                    FROM starlink.starlink_abonnement_paiement p
                    WHERE p.client_kit_abonnement_id = a.id
                    AND p.echeance_id = %s
                    AND EXTRACT(YEAR FROM p.date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE)
                )
                LIMIT 5;
        """, [echeance_id]) # LIMIT 5 c'est en enlever dans pro,

        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

    return [
        dict(zip(columns, row))
        for row in rows
    ]


def get_all_service_lines_by_client(client_id,echeance_id):
    query = """
        SELECT
            c.id,
            TRIM(c.email) AS email,
            c.telephone,
            c.nom AS client_name,
            c.code_new AS code,
            a.id AS abonnement_id,
            sat.prix_ttc AS montant,
            a.site,
            a.service_line AS sl
        FROM starlink.starlink_client c
        JOIN starlink.starlink_client_kit_abonnement a
            ON a.client_id = c.id
        JOIN starlink.starlink_type_abonnement sat
            ON sat.id = a.type_abonnement_id
        WHERE a.statut = 1
          AND c.id = %s
          AND NOT EXISTS (
              SELECT 1
              FROM starlink.starlink_abonnement_paiement p
              WHERE p.client_kit_abonnement_id = a.id
                AND p.echeance_id = %s
                AND EXTRACT(YEAR FROM p.date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE)
          )
    """

    with connection.cursor() as cursor:
        cursor.execute(query, [client_id,echeance_id])

        columns = [col[0] for col in cursor.description]

        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]




#------------------------------------------------------
def get_one_client_a_notifier(echeance_id,client_id):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT DISTINCT
                    c.id,
                    trim(c.email) AS email,
                    c.telephone,
                    c.nom,
                    c.code,
                    a.id AS abonnement_id,
                    sat.prix_ttc AS montant
                FROM starlink.starlink_client c
                JOIN starlink.starlink_client_kit_abonnement a
                    ON a.client_id = c.id
                JOIN starlink.starlink_type_abonnement sat
                    ON sat.id = a.type_abonnement_id
                WHERE a.statut = 1
                AND NOT EXISTS (
                    SELECT 1
                    FROM starlink.starlink_abonnement_paiement p
                    WHERE p.client_kit_abonnement_id = a.id
                    AND p.echeance_id = %s
                    AND a.client_id = %s
                    AND EXTRACT(YEAR FROM p.date_insertion) = EXTRACT(YEAR FROM CURRENT_DATE)
                )
                ;
        """, [echeance_id, client_id]) # LIMIT 5 c'est en enlever dans pro,
        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

    return [
        dict(zip(columns, row))
        for row in rows
    ]

#===========================================================

# # getAllEmail = starlink_notification_10_jr_avant.objects.all().values('email')
from  starlink_app.modules.starlink_client.models import StarlinkClient
from  starlink_app.modules.starlink_facture.models import starlink_facture
from  starlink_app.modules.starlink_echeance.models import StarlinkEcheance
from  starlink_app.modules.starlink_facture_type.models import starlink_facture_type
from starlink_app.modules.starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_type_abonnement.models import StarlinkTypeAbonnement
from django.utils import timezone


def message_get(client, date_echeance,type_notif):
    if type_notif==1:
        message=f"""Objet : Notification de renouvellement – Abonnement Starlink\n
        Bonjour {client},
        Votre abonnement Starlink arrive à échéance le {date_echeance}.
        Afin d’assurer la continuité de votre service, nous vous invitons à procéder à son renouvellement avant cette date.
        Notre équipe reste à votre disposition pour toute information complémentaire.
        Si le paiement a déjà été effectué, merci de ne pas tenir compte de ce message.
        """
    elif type_notif==2:
        message=f"""Rappel – Paiement imminent de votre abonnement Starlink\n
        Bonjour {client},
        Sauf erreur de notre part, le paiement de votre abonnement Starlink, n’a pas encore été enregistré.
        La date limite de règlement est fixée au {date_echeance}.
        Nous vous remercions de bien vouloir effectuer le paiement dans les meilleurs délais afin d’éviter toute interruption de service.
        Si le paiement a déjà été effectué, merci de ne pas tenir compte de ce message.
        """
    else:
        message=f"""Relance – Paiement en attente de votre abonnement Starlink\n
        Bonjour {client},
        À ce jour, le paiement de votre abonnement Starlink, arrivé à échéance le {date_echeance}, n’a pas encore été régularisé.
        Nous vous invitons à procéder au règlement dans les plus brefs délais afin d’éviter toute suspension de service.
        """
    return message

@api_view(['POST'])
def cron_job_notification_client(request):
    try:
        type_notification=request.data.get("type_notification_id")
        echeance_id=request.data.get("echeance_id")
        id_user=request.data.get("user_id")

        if not all([type_notification, echeance_id, id_user]):
            return Response(
                {
                    "error": "Paramètres requis manquants",
                    "required_fields": [
                        "type_notification_id",
                        "echeance_id",
                        "user_id"
                    ]
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        getAllEmail = [
            # 'marcellinlukindula@gmail.com',
            # 'martin@mediabox.bi',
            # 'alexis@mediabox.bi'
            # 'jean.luc@mediabox.bi',
            # 'chriscedrick4@gmail.com',
            'christa@mediabox.bi',
        ]

        #1 Notification — 10 jours avant l’échéance
        if type_notification==1:
            template="starlink_notification_10_jr_avant.html"
            subject="Notification de renouvellement – Abonnement Starlink"

        #2️ Rappel — 5 jours avant l’échéance
        elif type_notification==2:
            template="starlink_notification_5_jr_avant.html"
            subject="Rappel – Paiement imminent de votre abonnement Starlink"


        #3️ Relance — après échéance (retard de paiement)
        elif type_notification==3:
            template="starlink_notification_13_jr_apres.html"
            subject="Relance – Paiement en attente de votre abonnement Starlink"



        else:
            return Response("type_notification not valide")

        email_test='missionrdcbujumbura@gmail.com'

        get_client = get_client_a_notifier(echeance_id)
        i=0
        inser=starlink_notification_request.objects.create(
            echeance_id_id=echeance_id,
            type_notification_id_id=type_notification,
            user_id_id=id_user
        )
        dateGet=timezone.now()
        # date_ech = inser.date_insertion
        # date_ech = f"13/{dateGet.month}/{dateGet.year}"
        date_ech = date(dateGet.year, dateGet.month, 13)

        for item_email in get_client:
            i=i+1
            if not get_client:
                continue


            # 🔹 Récupération articles via SQL
            get_client_id=item_email['id']
            articles = get_client_articles(echeance_id,get_client_id)

            items = []
            for art in articles:
                items.append({
                    "type_abonnement": art["type_abonnement"],
                    "nb": art["nb"],
                    "prix_bif": art["prix_bif"],
                    "prix_htva": art["prix_htva"],
                    "prix_tva": art["prix_tva"],
                    "prix_ttc": art["prix_ttc"],
                    "site": art["site"]
                })

            data = {
                # Infos client (ACCÈS CORRECT)
                "client_name": item_email['nom'] or 'N/A',
                "client_contact_person":  'N/A',
                "client_nif": 'N/A',
                "client_address":  'N/A',
                "client_phone": item_email['telephone'] or 'N/A',
                "client_code": item_email['code'] or 'N/A',
                "client_email": item_email['email'] or 'N/A',


                "invoice_date": timezone.now().strftime("%d/%m/%Y"),
                'invoice_number': 'MBX 23/01-03/2026',


                # Articles (depuis la requête SQL)
                "items": items,

                # Conditions de paiement
                'payment_terms': {
                    'validity_days': '7 JOURS',
                    'payment_mode': 'Versement ou Virement bancaire au compte 0150801638106',
                    'bank': 'CRDB Bank Burundi',
                    'beneficiary': 'Mediabox Burundi',
                    'payment_proof': 'Dépôt de la preuve de paiement après paiement.'
                },

                # Informations abonnement
                'subscription_info': {
                    'billing_cycle': 'du 14 du mois en cours au 13 du mois suivant',
                    'activation_note': 'autre date que le 14',
                    'data_volume': '250 – 300 Mbps',
                    'speed_down': '1 Mbps',
                    'speed_up': '0.5 Mbps'
                }
            }


            for item in getAllEmail:

                pdf_file = generate_proforma_invoice_django(data)

                context = {
                    # "MESSAGE":message,
                    "EMAIL": item,
                    "TEMPLATE": template,
                    "SUBJECT": subject,
                    "ATTACHMENT": pdf_file,
                    "DATE_ECHEANCE":date_ech,
                    "NOM_CLIENT":item_email['client_name'],
                    "CONTACT":"info@mediabox.bi",
                    "YEAR":timezone.now().year,
                }
                # send=True
                send = send_email_auto(context)
                from datetime import datetime
                from django.db.models import Max

                today = datetime.now().strftime("%Y%m%d")

                last_facture = starlink_facture.objects.filter(
                    num_facture__startswith=f"FAC-{today}"
                ).aggregate(Max('num_facture'))

                last_num = last_facture['num_facture__max']

                if last_num:
                    last_index = int(last_num.split('-')[-1])
                    new_index = last_index + 1
                else:
                    new_index = 1

                # num_facture = f"DECL-{today}-{new_index:03d}"
                num_facture= generate_num_facture()


                typFacture=starlink_facture_type.objects.get(id=1)
                # echeance=StarlinkEcheance.objects.get(id=echeance_id)

            if send:
                if type_notification==1 :

                    notif=starlink_notification_10_jr_avant.objects.create(
                        message=message_get(item_email['client_name'], date_ech,type_notification),
                        email=item_email['email'],
                        document=pdf_file,
                        id_client_id=item_email['id']
                    )
                    starlink_facture.objects.create(
                        date_notification = notif.date_insertion,
                        client_id=item_email['id'],
                        date_echeance=date_ech,
                        num_facture=num_facture,
                        type_facture_id_id=typFacture,
                        statut_id_id=1,
                        abonnement_id_id=item_email['abonnement_id'],
                        montant=item_email['montant']
                    )
                elif type_notification==2:
                    starlink_notification_5_jr_avant.objects.create(
                        message=message_get(item_email['client_name'], date_ech,type_notification),
                        email=item_email['email'],
                        document=pdf_file,
                        id_client_id=item_email['id']
                    )
                else:
                    starlink_notification_13_jr_apres.objects.create(
                        message=message_get(item_email['client_name'], date_ech,type_notification),
                        email=item_email['email'],
                        document=pdf_file,
                        id_client_id=item_email['id']
                    )

        return Response(
            {"status": "Notifications envoyées avec succès"},
            status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )





#------------------------------------------------------------------
#------------------------------------------------------------------
from django.db import connection

def sql_get_next_echeance_id():
    query = """
    WITH parsed AS (
        SELECT
            id,
            CAST(split_part(description, ' ', 1) AS INTEGER) AS jour,
            CASE split_part(description, ' ', 2)
                WHEN 'Janvier' THEN 1
                WHEN 'Février' THEN 2
                WHEN 'Mars' THEN 3
                WHEN 'Avril' THEN 4
                WHEN 'Mai' THEN 5
                WHEN 'Juin' THEN 6
                WHEN 'Juillet' THEN 7
                WHEN 'Août' THEN 8
                WHEN 'Septembre' THEN 9
                WHEN 'Octobre' THEN 10
                WHEN 'Novembre' THEN 11
                WHEN 'Décembre' THEN 12
            END AS mois
        FROM starlink.starlink_echeance
    ),
    dates AS (
        SELECT
            id,
            MAKE_DATE(EXTRACT(YEAR FROM CURRENT_DATE)::int, mois, jour) AS date_debut
        FROM parsed
    ),
    adjusted AS (
        SELECT
            id,
            CASE
                WHEN date_debut <= CURRENT_DATE
                    THEN date_debut + INTERVAL '1 year'
                ELSE date_debut
            END AS prochaine_date
        FROM dates
    )
    SELECT id
    FROM adjusted
    ORDER BY prochaine_date ASC
    LIMIT 1;
    """

    with connection.cursor() as cursor:
        cursor.execute(query)
        row = cursor.fetchone()

    return row[0] if row else None
#------------------------------------------------------------------
#------------------------------------------------------------------
from datetime import datetime

MOIS = {
    "Janvier": 1, "Février": 2, "Mars": 3, "Avril": 4,
    "Mai": 5, "Juin": 6, "Juillet": 7, "Août": 8,
    "Septembre": 9, "Octobre": 10, "Novembre": 11, "Décembre": 12
}

def mois_plus_un(mois):
    return 1 if mois == 12 else mois + 1

def get_echeance_id():
    today = datetime.now()
    jour = today.day
    mois = today.month

    echeances = StarlinkEcheance.objects.all()

    for e in echeances:
        try:
            debut, fin = e.description.split(" - ")

            d_jour, d_mois = debut.split(" ")
            f_jour, f_mois = fin.split(" ")

            d_jour = int(d_jour)
            f_jour = int(f_jour)

            d_mois = MOIS[d_mois]
            f_mois = MOIS[f_mois]

            # ✅ Décalage d’un mois
            d_mois = mois_plus_un(d_mois)
            f_mois = mois_plus_un(f_mois)

            # Cas normal
            if d_mois <= f_mois:
                if (mois == d_mois and jour >= d_jour) or \
                   (mois == f_mois and jour <= f_jour) or \
                   (mois > d_mois and mois < f_mois):
                    return e.id

            # Cas chevauchement année
            else:
                if (mois == d_mois and jour >= d_jour) or \
                   (mois == f_mois and jour <= f_jour) or \
                   (mois > d_mois or mois < f_mois):
                    return e.id

        except Exception as ex:
            print("Erreur parsing:", ex)

    return None


from datetime import datetime
from django.db.models import Max

def generate_num_facture():

    today = datetime.now().strftime("%Y%m%d")

    last_facture = starlink_facture.objects.filter(
        num_facture__startswith=f"FAC-{today}"
    ).aggregate(Max('num_facture'))

    last_num = last_facture['num_facture__max']

    if last_num:
        last_index = int(last_num.split('-')[-1])
        new_index = last_index + 1
    else:
        new_index = 1

    num_facture = f"FAC-{today}-{new_index:03d}"
    return num_facture


@api_view(['GET'])
def cron_job_notification_client_auto(request):
    try:
        with transaction.atomic():
            # Configuration
            type_notification = 1
            getAllEmail = [
                'christa@mediabox.bi',
                'mushota09@gmail.com',
            ]

            # Configuration de la notification
            if type_notification == 1:
                template = "starlink_notification_10_jr_avant.html"
                subject = "Notification de renouvellement – Abonnement Starlink"

            # Récupération de l'échéance
            echeance_id = sql_get_next_echeance_id()
            echeance = StarlinkEcheance.objects.get(id=echeance_id)

            # Création de la requête de notification
            starlink_notification_request.objects.create(
                echeance_id_id=echeance_id,
                type_notification_id_id=type_notification,
            )

            dateGet = timezone.now()
            date_ech = f"13/{dateGet.month}/{dateGet.year}"
            date_ech_new = date(dateGet.year, dateGet.month, 13)

            # Récupération des clients à notifier
            get_client = get_client_a_notifier(echeance_id)

            if not get_client:
                return Response(
                    {"status": "Aucun client à notifier"},
                    status=status.HTTP_200_OK
                )

            stats = {
                "clients_traites": 0,
                "factures_crees": 0,
                "mails_envoyes": 0,
                "clients_deja_factures": 0,
                "clients_sans_articles": 0
            }

            # Traitement de chaque client
            for item_email in get_client:
                stats["clients_traites"] += 1

                # Vérifier si une facture existe déjà pour ce client et cette échéance
                existing_facture = starlink_facture.objects.filter(
                    client_id_id=item_email['id'],
                    echeance_id=echeance
                ).first()

                # Si la facture existe déjà, passer au client suivant
                if existing_facture:
                    stats["clients_deja_factures"] += 1
                    continue

                # Récupération des articles du client
                get_client_id = item_email['id']
                articles = get_client_articles(echeance_id, get_client_id)

                # Vérifier si le client a des articles
                if not articles:
                    stats["clients_sans_articles"] += 1
                    continue  # Pas d'articles, passer au client suivant

                # Récupération des recharges
                client_name_ = item_email['client_name']
                _list_kits_recharge = []
                all_service_lines = get_all_service_lines_by_client(get_client_id, echeance_id)

                # Variable pour stocker l'abonnement trouvé (instance)
                abonnement_trouve = None

                if all_service_lines:
                    for element in all_service_lines:
                        datas_recharge = get_recharges(
                            element['sl'],
                            client_name_,
                            element["site"]
                        )
                        if datas_recharge:
                            _list_kits_recharge.append(datas_recharge)

                            # Chercher l'abonnement en fonction des recharges
                            if not abonnement_trouve and datas_recharge.get('RecurringPerBillingCycle'):
                                per_block_amount_gb = datas_recharge['RecurringPerBillingCycle'].get('perBlockAmountGB', 0)
                                if per_block_amount_gb:
                                    abonnement_trouve = trouver_abonnement_par_recharge(
                                        get_client_id,
                                        element['sl'],
                                        per_block_amount_gb
                                    )

                # Calcul des totaux
                taxe_ott = 100000.0 * len(articles)
                sous_total = 0.0
                items = []

                for art in articles:
                    items.append({
                        "site": art["site"],
                        "type_abonnement": art["type_abonnement"],
                        "nb": art["nb"],
                        "prix_bif": art["prix_bif"],
                        "prix_htva": art["prix_htva"],
                        "prix_tva": art["prix_tva"],
                        "prix_ttc": art["prix_ttc"],
                    })
                    prix_ttc = parse_money(art['prix_ttc'])
                    sous_total += prix_ttc

                total_ttc = sous_total + taxe_ott

                # Génération du numéro de facture
                invoice_number = generate_num_facture()

                # Préparation des données pour la facture
                data = {
                    # Infos client
                    "client_name": item_email['client_name'] or 'N/A',
                    "client_contact_person": 'N/A',
                    "client_nif": 'N/A',
                    "client_address": 'N/A',
                    "client_phone": item_email['telephone'] or 'N/A',
                    "client_code": item_email['code'] or 'N/A',
                    "client_email": item_email['email'] or 'N/A',

                    "invoice_date": timezone.now().strftime("%d/%m/%Y"),
                    'invoice_number': invoice_number,

                    # Articles
                    "items": items,

                    # Recharges
                    "liste_data_recharge": _list_kits_recharge,

                    # Conditions de paiement
                    'payment_terms': {
                        'validity_days': '7 JOURS',
                        'payment_mode': 'Versement ou Virement bancaire au compte 0150801638106',
                        'bank': 'CRDB Bank Burundi',
                        'beneficiary': 'Mediabox Burundi',
                        'payment_proof': 'Dépôt de la preuve de paiement après paiement.'
                    },

                    # Informations abonnement
                    'subscription_info': {
                        'billing_cycle': 'du 14 du mois en cours au 13 du mois suivant',
                        'activation_note': 'autre date que le 14',
                        'data_volume': '250 – 300 Mbps',
                        'speed_down': '1 Mbps',
                        'speed_up': '0.5 Mbps'
                    }
                }

                # Génération du PDF
                pdf_file = generate_proforma_invoice_django(data)

                # Récupération du type de facture
                typFacture = starlink_facture_type.objects.get(id=1)

                # Création de la facture
                facture = starlink_facture.objects.create(
                    date_notification=timezone.now(),
                    client_id_id=item_email['id'],
                    date_echeance=date_ech_new,
                    num_facture=invoice_number,
                    path_facture=pdf_file,
                    type_facture_id=typFacture,
                    statut_id_id=1,
                    abonnement_id=abonnement_trouve,
                    montant=float(total_ttc),
                    echeance_id=echeance
                )
                stats["factures_crees"] += 1

                # Envoi des emails
                mail_sent = False
                for item in getAllEmail:
                    context = {
                        "EMAIL": item,
                        "TEMPLATE": template,
                        "SUBJECT": subject,
                        "ATTACHMENT": pdf_file,
                        "DATE_ECHEANCE": date_ech,
                        "NOM_CLIENT": item_email['client_name'],
                        "CONTACT": "info@mediabox.bi",
                        "YEAR": timezone.now().year,
                    }

                    send = send_email_auto(context)
                    if send:
                        mail_sent = True

                # Si l'email a été envoyé avec succès, créer la notification
                if mail_sent:
                    stats["mails_envoyes"] += 1

                    if type_notification == 1:
                        notif = starlink_notification_10_jr_avant.objects.create(
                            message=message_get(item_email['client_name'], date_ech, type_notification),
                            email=item_email['email'],
                            document=pdf_file,
                            id_client_id=item_email['id']
                        )
                        # Mettre à jour la date de notification dans la facture
                        facture.date_notification = notif.date_insertion
                        facture.save()

            # Retourner les statistiques
            return Response(
                {
                    "status": "Traitement terminé avec succès",
                    "statistiques": stats
                },
                status=status.HTTP_200_OK
            )

    except Exception as e:
        return Response(
            {
                "error": "Erreur lors du traitement automatique des notifications",
                "details": str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )



@api_view(['GET'])
def send_payment_reminder_to_client(request):
    try:
        type_notification = 3
        id_client = request.query_params.get("client_id")

        if not id_client:
            return Response(
                {
                    "error": "Paramètres requis manquants",
                    "required_fields": ["client_id"]
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        getAllEmail = [
            'jean.luc@mediabox.bi',
            'chriscedrick4@gmail.com',
            # 'bimotiva1@gmail.com',
        ]

        if type_notification == 3:
            template = "starlink_notification_relance.html"
            subject = "Relance – Paiement en attente de votre abonnement Starlink"

        echeance_id = sql_get_next_echeance_id()

        client = get_one_client_a_notifier(echeance_id, id_client)

        if not client:
            return Response(
                {"error": "Aucun client trouvé pour cette échéance"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Si la fonction retourne une liste, prendre le premier élément
        if isinstance(client, list):
            if len(client) == 0:
                return Response(
                    {"error": "Aucun client trouvé"},
                    status=status.HTTP_404_NOT_FOUND
                )
            client = client[0]

        dateGet = timezone.now()
        date_ech = f"13/{dateGet.month}/{dateGet.year}"
        date_ech_new = date(dateGet.year, dateGet.month, 13)

        invoice_number= generate_num_facture()
        # 🔹 Récupération articles via SQL
        get_client_id=client['id']
        articles = get_client_articles(echeance_id,get_client_id)
#=============================================
#=============================================
        taxe_ott = 100000.0
        total_ttc=0
        sous_total=0
        items = []
        for art in articles:
            items.append({
                "type_abonnement": art["type_abonnement"],
                "nb": art["nb"],
                "prix_bif": art["prix_bif"],
                "prix_htva": art["prix_htva"],
                "prix_tva": art["prix_tva"],
                "prix_ttc": art["prix_ttc"],
                "site": art["site"]
            })
        #     prix_ttc = parse_money(art['prix_ttc'])
        #     sous_total += prix_ttc
        # total_ttc = sous_total + taxe_ott

        data = {
            # Infos client (ACCÈS CORRECT)
            "client_name": client['nom'] or 'N/A',
            "client_contact_person":  'N/A',
            "client_nif": 'N/A',
            "client_address":  'N/A',
            "client_phone": client['telephone'] or 'N/A',
            "client_code": client['code'] or 'N/A',
            "client_email": client['email'] or 'N/A',

            "invoice_date": timezone.now().strftime("%d/%m/%Y"),
            'invoice_number': invoice_number,


            # Articles (depuis la requête SQL)
            "items": items,

            # Conditions de paiement
            'payment_terms': {
                'validity_days': '7 JOURS',
                'payment_mode': 'Versement ou Virement bancaire au compte 0150801638106',
                'bank': 'CRDB Bank Burundi',
                'beneficiary': 'Mediabox Burundi',
                'payment_proof': 'Dépôt de la preuve de paiement après paiement.'
            },

            # Informations abonnement
            'subscription_info': {
                'billing_cycle': 'du 14 du mois en cours au 13 du mois suivant',
                'activation_note': 'autre date que le 14',
                'data_volume': '250 – 300 Mbps',
                'speed_down': '1 Mbps',
                'speed_up': '0.5 Mbps'
            }
        }

        for email in getAllEmail:
            pdf_file = generate_proforma_invoice_django(data)

            context = {
                "EMAIL": email,
                "TEMPLATE": template,
                "SUBJECT": subject,
                "ATTACHMENT": pdf_file,
                "DATE_ECHEANCE": date_ech,
                "NOM_CLIENT": client.get('nom', 'N/A'),
                "CONTACT": "info@mediabox.bi",
                "YEAR": dateGet.year,
            }



            send_email_auto(context)

        return Response(
            {
                "status": "Notifications de relance envoyées avec succès",
                "client": client.get('nom', '')
            },
            status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
#-----------------
@api_view(['GET'])
def preview_def(request):
    """
    Preview PDF Proforma Invoice dans le navigateur
    """

    # ⚠️ Données de test / mock (tu peux remplacer par DB)
    data = {
        "invoice_date": datetime.now().strftime("%d/%m/%Y"),
        "client_name": "CLIENT TEST",
        "client_contact_person": "John Doe",
        "client_nif": "123456789",
        "client_address": "Bujumbura, Burundi",
        "client_phone": "+257 79 000 000",
        "client_code": "CLT-001",
        "client_email": "client@test.com",

        "items": [
            {
                "type_abonnement": "Starlink Business",
                "nb": 1,
                "prix_bif": "1 000 000",
                "prix_htva": "1 000 000",
                "prix_tva": "180 000",
                "prix_ttc": "1 180 000",
                "site": "Bujumbura"
            }
        ],

        "payment_terms": {
            "validity_days": "15 jours",
            "payment_mode": "Virement bancaire",
            "bank": "BANCOBU",
            "beneficiary": "MEDIABOX BURUNDI S.A",
            "payment_proof": "Merci d’envoyer la preuve de paiement.",
        },

        "subscription_info": {
            "billing_cycle": "du 14 au 13",
            "activation_note": "activation immédiate",
            "data_volume": "1 To",
            "speed_down": "220 Mbps",
            "speed_up": "25 Mbps",
        }
    }

    # Génération du PDF
    pdf_file = generate_proforma_invoice_django(data)

    # Réponse HTTP pour preview
    response = HttpResponse(
        pdf_file,
        content_type='application/pdf'
    )

    response['Content-Disposition'] = 'inline; filename="proforma_preview.pdf"'

    return response



#==================================================================
# NOUVEL ENDPOINT: Récupérer les articles et recharges d'un client
#==================================================================
@api_view(['GET'])
def get_client_articles_and_recharges(request):
    """
    Endpoint pour récupérer les articles d'un client et ses recharges

    Paramètres GET:
    - echeance_id: ID de l'échéance
    - client_id: ID du client

    Retourne:
    - articles: Liste des articles du client (abonnements)
    - recharges: Liste des recharges pour chaque service line du client
    - totaux: Sous-total, taxe OTT et total TTC
    """
    try:
        echeance_id = request.GET.get('echeance_id')
        client_id = request.GET.get('client_id')

        # Validation des paramètres
        if not echeance_id or not client_id:
            return Response(
                {
                    "error": "Paramètres requis manquants",
                    "required_fields": ["echeance_id", "client_id"]
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Récupération des articles du client
        articles = get_client_articles(echeance_id, client_id)

        if not articles:
            return Response(
                {
                    "message": "Aucun article trouvé pour ce client",
                    "articles": [],
                    "recharges": [],
                    "totaux": {
                        "sous_total": 0,
                        "taxe_ott": 0,
                        "total_ttc": 0
                    }
                },
                status=status.HTTP_200_OK
            )

        # Récupération des recharges pour chaque service line
        _list_kits_recharge = []
        all_service_lines = get_all_service_lines_by_client(client_id, echeance_id)

        if all_service_lines:
            for element in all_service_lines:
                # Récupérer toutes les recharges du service line
                datas_recharge = get_recharges(
                    element['sl'],
                    element['client_name'],
                    element["site"]
                )
                if datas_recharge:
                    _list_kits_recharge.append(datas_recharge)

        # Calcul des totaux
        taxe_ott = 100000.0 * len(articles)
        sous_total = 0.0

        for art in articles:
            prix_ttc = parse_money(art.get('prix_ttc', 0))
            sous_total += prix_ttc

        total_ttc = sous_total + taxe_ott

        # Formatage de la réponse
        response_data = {
            "articles": articles,
            "recharges": _list_kits_recharge,
            "totaux": {
                "sous_total": sous_total,
                "sous_total_formatted": format_money(sous_total),
                "taxe_ott": taxe_ott,
                "taxe_ott_formatted": format_money(taxe_ott),
                "total_ttc": total_ttc,
                "total_ttc_formatted": format_money(total_ttc)
            },
            "nombre_articles": len(articles),
            "nombre_recharges": len(_list_kits_recharge)
        }

        return Response(response_data, status=status.HTTP_200_OK)

    except Exception as e:
        return Response(
            {
                "error": "Erreur lors de la récupération des données",
                "details": str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


#==================================================================
# Fonction utilitaire: Trouver l'abonnement_id correspondant
#==================================================================
def trouver_abonnement_par_recharge(client_id, service_line, per_block_amount_gb):
    """
    Trouve l'abonnement (instance) correspondant en fonction du perBlockAmountGB

    Args:
        client_id: ID du client
        service_line: Service line du client
        per_block_amount_gb: Valeur perBlockAmountGB depuis les recharges

    Returns:
        abonnement: Instance de StarlinkClientKitAbonnement, ou None si non trouvé
    """
    try:
        print(f"[DEBUG] Recherche abonnement pour client_id={client_id}, service_line={service_line}, per_block_amount_gb={per_block_amount_gb}")

        # Chercher d'abord l'abonnement par service_line et client_id
        abonnements = StarlinkClientKitAbonnement.objects.filter(
            client_id=client_id,
            service_line=service_line
        )

        print(f"[DEBUG] Nombre d'abonnements trouvés: {abonnements.count()}")

        if not abonnements.exists():
            print(f"[DEBUG] Aucun abonnement trouvé pour ce client et service_line")
            return None

        # Pour chaque abonnement, vérifier si le type_abonnement.description correspond
        # au per_block_amount_gb
        for i, abonnement in enumerate(abonnements):
            print(f"[DEBUG] Analyse de l'abonnement {i+1}: id={abonnement.id}, type_abonnement_id={abonnement.type_abonnement_id}")

            if abonnement.type_abonnement_id:
                try:
                    # Récupérer le type d'abonnement
                    type_abonnement = StarlinkTypeAbonnement.objects.get(id=abonnement.type_abonnement_id)
                    description = type_abonnement.description
                    print(f"[DEBUG] Description type_abonnement: '{description}'")

                    if description and per_block_amount_gb:
                        # Extraire la valeur numérique et l'unité de la description
                        import re

                        # Pattern pour extraire nombre et unité
                        # Exemples: "Abonnement 500 GB", "Abonnement 1 TB", "Abonnement 4.5 T"
                        pattern = r'(\d+(?:\.\d+)?)\s*(GB|TB|T|Go|Mo|KO)?'
                        match = re.search(pattern, description, re.IGNORECASE)

                        if match:
                            description_value = float(match.group(1))
                            description_unit = match.group(2) or ''
                            description_unit = description_unit.upper()

                            print(f"[DEBUG] Regex match: valeur={description_value}, unité='{description_unit}'")

                            # Convertir en GB si nécessaire
                            if description_unit in ['TB', 'T']:
                                description_gb = description_value * 1000  # 1 TB = 1000 GB
                                print(f"[DEBUG] Conversion TB/T vers GB: {description_value} {description_unit} = {description_gb} GB")
                            else:
                                description_gb = description_value  # GB ou unité non spécifiée
                                print(f"[DEBUG] Considéré comme GB: {description_gb} GB")

                            # Comparer avec une tolérance (10% ou 50GB max)
                            tolerance = max(50, per_block_amount_gb * 0.1)  # 10% ou 50GB minimum
                            diff = abs(description_gb - per_block_amount_gb)
                            print(f"[DEBUG] Comparaison: {description_gb} GB vs {per_block_amount_gb} GB, diff={diff}, tolerance={tolerance}")

                            if diff <= tolerance:
                                print(f"[DEBUG] Correspondance trouvée! Différence {diff} <= tolérance {tolerance}")
                                return abonnement
                            else:
                                print(f"[DEBUG] Pas de correspondance: différence {diff} > tolérance {tolerance}")

                        else:
                            print(f"[DEBUG] Aucun match regex dans la description")

                        # Méthode de secours: chercher le nombre exact dans la description
                        per_block_int = int(per_block_amount_gb)
                        per_block_str = str(per_block_int)

                        print(f"[DEBUG] Méthode de secours: recherche de '{per_block_str}' dans '{description}'")

                        # Vérifier si le nombre exact est dans la description
                        if per_block_str in description:
                            print(f"[DEBUG] Trouvé via méthode de secours 1")
                            return abonnement

                        # Vérifier si c'est un multiple proche (ex: 500 dans "Abonnement 500 GB")
                        # Enlever les espaces et vérifier
                        description_no_spaces = description.replace(" ", "")
                        print(f"[DEBUG] Méthode de secours 2: recherche de '{per_block_str}' dans '{description_no_spaces}'")
                        if per_block_str in description_no_spaces:
                            print(f"[DEBUG] Trouvé via méthode de secours 2")
                            return abonnement

                except StarlinkTypeAbonnement.DoesNotExist:
                    print(f"[DEBUG] Type_abonnement {abonnement.type_abonnement_id} non trouvé")
                    continue

        # Si aucun abonnement ne correspond exactement, prendre le premier abonnement actif
        first_abonnement = abonnements.filter(statut=1).first()
        if first_abonnement:
            print(f"[DEBUG] Aucune correspondance exacte, retour du premier abonnement actif: id={first_abonnement.id}")
            return first_abonnement

        # Sinon, prendre le premier abonnement trouvé
        result = abonnements.first()
        print(f"[DEBUG] Aucun abonnement actif, retour du premier abonnement trouvé: id={result.id if result else None}")
        return result

    except Exception as e:
        print(f"[DEBUG] Erreur lors de la recherche de l'abonnement: {e}")
        return None
