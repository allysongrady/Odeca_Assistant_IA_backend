from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Ajoute le champ sigle à la table vision_institution'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Vérifier si la colonne existe déjà
            cursor.execute("""
                SELECT EXISTS (
                    SELECT 1 
                    FROM information_schema.columns 
                    WHERE table_schema = 'vision' 
                    AND table_name = 'vision_institution' 
                    AND column_name = 'sigle'
                );
            """)
            
            exists = cursor.fetchone()[0]
            
            if not exists:
                # Ajouter la colonne
                cursor.execute("""
                    ALTER TABLE vision.vision_institution 
                    ADD COLUMN sigle character varying(255);
                """)
                self.stdout.write(
                    self.style.SUCCESS('✓ Colonne "sigle" ajoutée avec succès à vision_institution')
                )
            else:
                self.stdout.write(
                    self.style.WARNING('⚠ La colonne "sigle" existe déjà dans vision_institution')
                )
