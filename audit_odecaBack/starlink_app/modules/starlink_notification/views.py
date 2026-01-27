from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import starlink_notification
from .serialisers import J_starlink_notificationSerializer, I_starlink_notificationSerializer
from .filter import starlink_notificationFilter

from other_modules.email_config import *

class starlink_notificationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification.objects.all()
    serializer_class_read = J_starlink_notificationSerializer
    serializer_class_write = I_starlink_notificationSerializer
    filterset_class = starlink_notificationFilter
    search_fields = []
   
    permit_list_expands = [
        'id_user'
    ]




# import io
# from reportlab.lib.pagesizes import A4
# from reportlab.pdfgen import canvas
# from django.core.files.base import ContentFile
# from datetime import datetime
# from rest_framework.decorators import api_view

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status


# def generate_notification_pdf(data):
#     buffer = io.BytesIO()
#     p = canvas.Canvas(buffer, pagesize=A4)

#     width, height = A4
#     y = height - 50

#     p.setFont("Helvetica-Bold", 14)
#     p.drawString(50, y, "STARLINK - NOTIFICATION CLIENT")

#     y -= 40
#     p.setFont("Helvetica", 11)
#     p.drawString(50, y, f"Date : {datetime.now().strftime('%d/%m/%Y')}")

#     y -= 30
#     p.drawString(50, y, f"Email destinataire : {data['email']}")

#     y -= 40
#     p.drawString(50, y, "Message :")

#     y -= 20
#     text = p.beginText(50, y)
#     text.setFont("Helvetica", 11)

#     for line in data['message'].split("\n"):
#         text.textLine(line)

#     p.drawText(text)

#     p.showPage()
#     p.save()

#     buffer.seek(0)

#     filename = f"notification_{datetime.now().strftime('%d_%m_%Y_%H%M%S')}.pdf"
#     return ContentFile(buffer.read(), name=filename)


#=================================================================================================
#=================================================================================================
"""
Version Django-compatible pour la génération de factures proforma
Peut être utilisée dans vos views Django
"""

# import io
# from datetime import datetime
# from django.core.files.base import ContentFile
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.lib.units import mm
# from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT





"""
Version améliorée de la génération de factures proforma avec design exact Mediabox
Respecte les couleurs, backgrounds et le logo comme dans les images fournies
"""

import io
from datetime import datetime
try:
    from django.core.files.base import ContentFile
    DJANGO_AVAILABLE = True
except ImportError:
    DJANGO_AVAILABLE = False
    ContentFile = None

# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.lib.units import mm
# from reportlab.platypus import (
#     SimpleDocTemplate, Table, TableStyle, Paragraph, 
#     Spacer, PageBreak, Image as RLImage, KeepTogether
# )
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
# from reportlab.pdfgen import canvas
# from reportlab.platypus.frames import Frame
# from reportlab.platypus.doctemplate import PageTemplate


# class MediaboxInvoiceTemplate(SimpleDocTemplate):
#     """Template personnalisé avec en-tête et pied de page Mediabox"""
    
#     def __init__(self, *args, **kwargs):
#         SimpleDocTemplate.__init__(self, *args, **kwargs)
        
#     def build(self, flowables, onFirstPage=None, onLaterPages=None, canvasmaker=canvas.Canvas):
#         """Override build pour ajouter header/footer personnalisés"""
#         self._calc()
#         frameT = Frame(
#             self.leftMargin, 
#             self.bottomMargin, 
#             self.width, 
#             self.height, 
#             id='normal'
#         )
        
#         self.addPageTemplates([
#             PageTemplate(id='First', frames=frameT, onPage=self.add_header_footer_first),
#             PageTemplate(id='Later', frames=frameT, onPage=self.add_header_footer_later)
#         ])
        
#         SimpleDocTemplate.build(self, flowables, canvasmaker=canvasmaker)
    
#     def add_header_footer_first(self, canvas, doc):
#         """En-tête et pied de page pour la première page"""
#         canvas.saveState()
        
#         # Background gris foncé pour l'en-tête
#         canvas.setFillColor(colors.HexColor('#3D3D3D'))
#         canvas.rect(0, A4[1] - 150, A4[0], 150, fill=True, stroke=False)
        
#         # Ligne orange sous l'en-tête
#         canvas.setFillColor(colors.HexColor('#f58424'))
#         canvas.rect(0, A4[1] - 155, A4[0], 8, fill=True, stroke=False)
        
#         canvas.restoreState()
    
#     def add_header_footer_later(self, canvas, doc):
#         """En-tête et pied de page pour les pages suivantes"""
#         canvas.saveState()
        
#         # Pied de page avec informations de contact
#         canvas.setFont('Helvetica', 8)
#         canvas.setFillColor(colors.HexColor('#3D3D3D'))
        
#         footer_y = 30
#         page_width = A4[0]
        
#         # Email
#         canvas.drawString(50, footer_y, '✉ info@mediabox.bi')
        
#         # Website
#         canvas.drawString(180, footer_y, '🌐 www.mediabox.bi')
        
#         # Adresse
#         canvas.drawString(310, footer_y, '📍 64,Boulevard de Mwezi Gisabo, Mukaza - Kiriri Bujumbura - Burundi')
        
#         canvas.restoreState()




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
    
#     # Colonne gauche : Logo MEDIABOX
#     logo_text = Paragraph('<b>MEDIABOX</b>', logo_style)
#     tagline = Paragraph('Experience<br/>Tomorrow,<br/>Today.', tagline_style)
    
#     # Colonne droite : Titre et infos
#     title = Paragraph('<b>FACTURE PROFORMA</b>', title_style)
#     invoice_num = Paragraph('MEDIABOX BURUNDI S.A', invoice_number_style)
#     date_text = Paragraph(f'<b>{data["invoice_date"]}</b>', date_style)
    
#     # Créer le tableau d'en-tête
#     header_data = [
#         [
#             [logo_text, tagline],
#             [title, invoice_num, Spacer(1, 10), date_text]
#         ]
#     ]
    
#     header_table = Table(header_data, colWidths=[250, 250])
#     header_table.setStyle(TableStyle([
#         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#         ('ALIGN', (0, 0), (0, 0), 'LEFT'),
#         ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
#         ('TOPPADDING', (0, 0), (-1, -1), 0),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
#     ]))
    
#     # Spacer pour descendre le contenu sous le header gris
#     story.append(Spacer(1, -130))  # Remonter dans la zone du header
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
#         [Paragraph('Commune : <b>Mukaza</b>', normal_style), Paragraph('<b>64, Boulevard MWEZiGISABO</b>', normal_style)],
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
#         [Paragraph(f'NIF : <b>{data["client_nif"]}</b>', normal_style), ''],
#         [Paragraph(f'Adresse : <b>{data["client_address"]}</b>', normal_style), ''],
#         [Paragraph(f'Téléphone : <b>{data["client_phone"]}</b>', normal_style), ''],
#         [Paragraph(f'Code client : <b>{data["client_code"]}</b>', normal_style), ''],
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
#             Paragraph('<b>Type abonnement</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Nb</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Prix BIF<br/>mensuel /<br/>BIF</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>Prix Total<br/>HTVA / BIF</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>TVA (18%)</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER)),
#             Paragraph('<b>TTC (BIF)</b>', ParagraphStyle('header', fontSize=9, textColor=colors.white, alignment=TA_CENTER))
#         ]
#     ]
    
#     items_rows = []
#     for item in data['items']:
#         items_rows.append([
#             item['type_abonnement'],
#             item['nb'],
#             item['prix_bif'],
#             item['prix_htva'],
#             item['prix_tva'],
#             item['prix_ttc']

           
#         ])
    
#     # Lignes de totaux
#     items_rows.append([
#         Paragraph('<b>SOUS TOTAL</b>', ParagraphStyle('total', fontSize=9)),
#         '', '', '', '', 
#         Paragraph(f'<b>{data["subtotal"]}</b>', ParagraphStyle('total', fontSize=9, alignment=TA_CENTER))
#     ])
#     items_rows.append([
#         Paragraph('<b>TAXE OTT</b>', ParagraphStyle('total', fontSize=9)),
#         '', '', '', '', 
#         Paragraph(f'<b>{data["taxe_ott"]}</b>', ParagraphStyle('total', fontSize=9, alignment=TA_CENTER))
#     ])
#     items_rows.append([
#         Paragraph('<b>TOTAL TTC (BIF)</b>', ParagraphStyle('total', fontSize=10, textColor=colors.white, fontName='Helvetica-Bold')),
#         '', '', '', '', 
#         Paragraph(f'<b>{data["total_ttc"]}</b>', ParagraphStyle('total', fontSize=10, textColor=colors.white, fontName='Helvetica-Bold', alignment=TA_CENTER))
#     ])
    
#     items_data = items_header + items_rows
    
#     items_table = Table(items_data, colWidths=[120, 80, 70, 70, 70, 70])
#     items_table.setStyle(TableStyle([
#         # En-tête (fond noir, texte blanc)
#         ('BACKGROUND', (0, 0), (-1, 0), colors.black),
#         ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
#         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
#         ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
#         ('FONTSIZE', (0, 0), (-1, 0), 9),
#         ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
#         ('TOPPADDING', (0, 0), (-1, 0), 10),
        
#         # Corps du tableau (fond gris clair)
#         ('BACKGROUND', (0, 1), (-1, -4), colors.HexColor('#E8E8E8')),
#         ('FONTSIZE', (0, 1), (-1, -4), 9),
#         ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('GRID', (0, 0), (-1, -4), 0.5, colors.grey),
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
#         ('SPAN', (0, -3), (4, -3)),
#         ('SPAN', (0, -2), (4, -2)),
#         ('SPAN', (0, -1), (4, -1)),
        
#         ('GRID', (0, -3), (-1, -1), 0.5, colors.grey),
#     ]))
    
#     story.append(items_table)
#     # story.append(PageBreak())
#     story.append(Spacer(1, 15))
    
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
    
#     # ============ SIGNATURE/CACHET ============
#     # Note: Pour ajouter une vraie image de cachet, décommentez et ajoutez le chemin de l'image
#     # if 'stamp_image_path' in data:
#     #     stamp = RLImage(data['stamp_image_path'], width=100, height=100)
#     #     stamp_table = Table([[stamp]], colWidths=[500])
#     #     stamp_table.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'RIGHT')]))
#     #     story.append(stamp_table)
    
#     signature_text = Paragraph('<para align=right><b>Cachet et Signature</b><br/><br/><br/></para>', normal_style)
#     story.append(signature_text)
    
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




# # ============ EXEMPLE D'UTILISATION DANS UNE VUE DJANGO ============

# @api_view(['GET'])
# def preview_pdf(request):
   
    
#     try:
#         # Récupérer les paramètres de la requête
#         invoice_id = request.query_params.get('invoice_id', None)
#         test_mode = request.query_params.get('test', 'false').lower() == 'true'
        
#         # Si un ID de facture est fourni, récupérer les données de la base de données
#         if invoice_id and not test_mode:
#             try:
#                 # Importez votre modèle Invoice
#                 # from .models import Invoice
#                 # invoice = Invoice.objects.get(id=invoice_id)
                
#                 # Construire les données à partir de l'objet invoice
#                 data = {
#                     'invoice_number': f'MBX {datetime.now().strftime("%d/%m-%m/%Y")}',
#                     'invoice_date': datetime.now().strftime('%A %d %B %Y'),
                    
#                     # Informations vendeur (à adapter selon votre configuration)
#                     'vendor_name': 'MEDIABOX BURUNDI S.A',
#                     'vendor_nif': '4000631509',
#                     'vendor_rc': 'N° 05887',
#                     'vendor_commune': 'Mukaza',
#                     'vendor_activity': 'Informatique',
#                     'vendor_fiscal_center': 'DGC',
#                     'vendor_phone': '(+257) 76 126 000',
#                     'vendor_address': '64, Boulevard MWEZiGISABO',
#                     'vendor_email': 'info@mediabox.bi',
#                     'vendor_website': 'starlink@mediabox.bi',
                    
#                     # Informations client (depuis la base de données)
#                     # 'client_name': invoice.client.name,
#                     # 'client_contact_person': invoice.client.contact_person,
#                     # 'client_nif': invoice.client.nif or 'N/A',
#                     # 'client_address': invoice.client.address,
#                     # 'client_phone': invoice.client.phone,
#                     # 'client_code': invoice.client.code,
#                     # 'client_email': invoice.client.email,
                    
#                     # Articles (depuis la base de données)
#                     # 'items': [
#                     #     {
#                     #         'designation': item.description,
#                     #         'quantity': item.quantity,
#                     #         'unit_price': f'{item.unit_price:,.0f}'.replace(',', ' '),
#                     #         'total_htva': f'{item.total_ht:,.0f}'.replace(',', ' '),
#                     #         'tva': f'{item.tva_amount:,.0f}'.replace(',', ' '),
#                     #         'ttc': f'{item.total_ttc:,.0f}'.replace(',', ' ')
#                     #     }
#                     #     for item in invoice.items.all()
#                     # ],
                    
#                     # Totaux (calculés depuis la base de données)
#                     # 'subtotal': f'{invoice.subtotal:,.0f}'.replace(',', ' '),
#                     # 'taxe_ott': f'{invoice.taxe_ott:,.0f}'.replace(',', ' '),
#                     # 'total_ttc': f'{invoice.total_ttc:,.0f}'.replace(',', ' '),
#                 }
                
#             except Exception as e:
#                 return Response(
#                     {'error': f'Facture non trouvée: {str(e)}'},
#                     status=status.HTTP_404_NOT_FOUND
#                 )
        
#         else:
#             # Mode test : générer une facture exemple
#             data = {
#                 'invoice_number': 'MBX 23/01-03/2026',
#                 'invoice_date': 'Vendredi 23 Janvier 2026',
                
#                 # Informations vendeur
#                 'vendor_name': 'MEDIABOX BURUNDI S.A',
#                 'vendor_nif': '4000631509',
#                 'vendor_rc': 'N° 05887',
#                 'vendor_commune': 'Mukaza',
#                 'vendor_activity': 'Informatique',
#                 'vendor_fiscal_center': 'DGC',
#                 'vendor_phone': '(+257) 76 126 000',
#                 'vendor_address': '64, Boulevard MWEZiGISABO',
#                 'vendor_email': 'info@mediabox.bi',
#                 'vendor_website': 'starlink@mediabox.bi',
                
#                 # Informations client
#                 'client_name': 'CLIENT TEST',
#                 'client_contact_person': 'CONTACT TEST',
#                 'client_nif': 'N/A',
#                 'client_address': 'Quartier Test',
#                 'client_phone': '+257 XX XX XX XX',
#                 'client_code': 'CLI9999',
#                 'client_email': 'test@example.com',
                
#                 # Articles
#                 'items': [
#                     {
#                         'type_abonnement': '1 TB Données prioritaires Locales',
#                         'nb': 'Du 23/12 au 12/1\n(21 jrs)',
#                         'prix_bif': '960 000',
#                         'prix_htva': '672 000',
#                         'prix_tva': '120 960',
#                         'prix_ttc': '792 960'
#                     }
#                 ],
                
#                 # Totaux
#                 'subtotal': '792 960',
#                 'taxe_ott': '100 000',
#                 'total_ttc': '892 960',
                
#                 # Conditions de paiement
#                 'payment_terms': {
#                     'validity_days': '7 JOURS',
#                     'payment_mode': 'Versement ou Virement bancaire au compte 0150801638106',
#                     'bank': 'CRDB Bank Burundi',
#                     'beneficiary': 'Mediabox Burundi',
#                     'payment_proof': 'Dépôt de la preuve de paiement après paiement.'
#                 },
                
#                 # Informations abonnement
#                 'subscription_info': {
#                     'billing_cycle': 'du 14 du mois en cours au 13 du mois suivant',
#                     'activation_note': 'autre date que le 14',
#                     'data_volume': '250 – 300 Mbps',
#                     'speed_down': '1 Mbps',
#                     'speed_up': '0.5 Mbps'
#                 }
#             }
        
#         # Générer le PDF
        
#         pdf_buffer = generate_proforma_invoice_django(data)
        
#         # Retourner le PDF pour affichage dans le navigateur
#         response = HttpResponse(pdf_buffer.read(), content_type='application/pdf')
        
#         # Pour afficher dans le navigateur (inline) au lieu de télécharger
#         response['Content-Disposition'] = f'inline; filename="facture_preview_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
        
#         # Pour forcer le téléchargement, utilisez 'attachment' au lieu de 'inline'
#         # response['Content-Disposition'] = f'attachment; filename="facture_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
        
#         return response
        
#     except Exception as e:
#         return Response(
#             {'error': f'Erreur lors de la génération du PDF: {str(e)}'},
#             status=status.HTTP_500_INTERNAL_SERVER_ERROR
#         ) 
# #=================================================================================================
#=================================================================================================
from django.db import connection


def get_client_articles(code_client):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT *
            FROM starlink.starlink_get_facture
            WHERE code_client = %s
        """, [code_client])

        columns = [col[0] for col in cursor.description]
        rows = cursor.fetchall()

    return [
        dict(zip(columns, row))
        for row in rows
    ]



# # getAllEmail = starlink_notification.objects.all().values('email')
from  starlink_app.modules.starlink_client.models import StarlinkClient

# @api_view(['GET'])
# def cron_job_notification_client(request):
#     try:
#         getAllEmail = [
#             'marcellinlukindula@gmail.com'
#             'martin@mediabox.bi'
#         ]
#         message = f"contenu du message ici"

#         for item_email in getAllEmail:
#             get_client = StarlinkClient.objects.get(email=item_email)
#             if not get_client:
#                 continue
                

#             # 🔹 Récupération articles via SQL
#             get_client_code=get_client.get('code',None)
#             articles = get_client_articles(get_client_code)

#             items = []
#             for art in articles:
#                 items.append({
#                     "designation": art.get("type_abonnement",""),
#                     "quantity": art.get("nb",""),
#                     "unit_price": art.get("prix_bif",""),
#                     "htva": art.get("prix_htva",""),
#                     "tva": art.get("prix_tva",""),
#                     "ttc": art.get("prix_ttc","")
#                 })

#             data = {
#                 # Infos client
#                 "client_name": get_client.get('nom','N/A'),
#                 "client_contact_person": get_client.get('client_contact_person','N/A'),
#                 "client_nif": get_client.get('client_nif','N/A'),
#                 "client_address":get_client.get('client_address','N/A'),
#                 "client_phone": get_client.get('telephone','N/A'),
#                 "client_code": get_client.get('code','N/A'),
#                 "client_email": get_client.get('email','N/A'),

#                 # Articles (depuis la requête SQL)
#                 "items": items,

#                 # Conditions de paiement
#                 'payment_terms': {
#                     'validity_days': '7 JOURS',
#                     'payment_mode': 'Versement ou Virement bancaire au compte 0150801638106',
#                     'bank': 'CRDB Bank Burundi',
#                     'beneficiary': 'Mediabox Burundi',
#                     'payment_proof': 'Dépôt de la preuve de paiement après paiement.'
#                 },
                
#                 # Informations abonnement
#                 'subscription_info': {
#                     'billing_cycle': 'du 14 du mois en cours au 13 du mois suivant',
#                     'activation_note': 'autre date que le 14',
#                     'data_volume': '250 – 300 Mbps',
#                     'speed_down': '1 Mbps',
#                     'speed_up': '0.5 Mbps'
#                 }
#             }

#             pdf_file = generate_proforma_invoice_django(data)

#             context = {
#                 "MESSAGE": message,
#                 "EMAIL": item_email,
#                 "TEMPLATE": "starlink_notification.html",
#                 "SUBJECT": "Rappel – Facture proforma",
#                 "ATTACHMENT": pdf_file,
#             }

#             send = send_email_auto(context)

#             if send:
#                 serializer = I_starlink_notificationSerializer(
#                     data={
#                         "message": message,
#                         "email": item_email,
#                         "document": pdf_file,
#                     }
#                 )
#                 serializer.is_valid(raise_exception=True)
#                 serializer.save()

#         return Response(
#             {"status": "Notifications envoyées avec succès"},
#             status=status.HTTP_200_OK
#         )

#     except Exception as e:
#         return Response(
#             {"error": str(e)},
#             status=status.HTTP_500_INTERNAL_SERVER_ERROR
#         )

# def cron_job_notification_client(request):
#     try:
#         getAllEmail = ['marcellinlukindula@gmail.com','martin@mediabox.bi']
#         # getAllEmail = starlink_notification.objects.all().values('email')

#         message = f"contenu du message ici"
#         id_user = None

#         for item_email in getAllEmail:
#             get_client=StarlinkClient.objects.filter(email=item_email).first()
#             data={

#                 # Informations client
#                 'client_name': get_client.get('nom','N/A'),
#                 'client_contact_person': get_client.get('client_contact_person','N/A'),
#                 'client_nif': get_client.get('client_nif','N/A'),
#                 'client_address': get_client.get('client_address','N/A'),
#                 'client_phone':get_client.get('telephone','N/A'),
#                 'client_code': get_client.get('code','N/A'),
#                 'client_email': get_client.get('email','N/A'),

#                 # Articles
#                 'items': [
#                     {
                        
#                     }
#                 ],

#             }

#             pdf_file = generate_proforma_invoice_django(data)

#             context = {
#                 "MESSAGE": message,
#                 "EMAIL": item_email,
#                 "TEMPLATE": "starlink_notification.html",
#                 "SUBJECT": "Notification Starlink",
#                 "ATTACHMENT": pdf_file,
#             }

#             # send = True  # 🔧 TEMPORAIRE pour test
#             send = send_email_auto(context)

#             if send:
#                 data = {
#                     "message": message,
#                     "email": item_email,
#                     # "id_user": id_user,
#                     "document": pdf_file,
#                 }

#                 serializer = I_starlink_notificationSerializer(data=data)
#                 serializer.is_valid(raise_exception=True)
#                 serializer.save()

#         return Response(
#             {"status": "Notifications envoyées avec succès"},
#             status=status.HTTP_200_OK
#         )

#     except Exception as e:
#         return Response(
#             {"error": str(e)},
#             status=status.HTTP_500_INTERNAL_SERVER_ERROR
#         )
    
   