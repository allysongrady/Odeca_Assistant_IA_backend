from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Ajoute le champ niveau à la table vision_realisation_statut'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Vérifier si la colonne existe déjà
            cursor.execute("""
                SELECT EXISTS (
                    SELECT 1 
                    FROM information_schema.columns 
                    WHERE table_schema = 'vision' 
                    AND table_name = 'vision_realisation_statut' 
                    AND column_name = 'niveau'
                );
            """)
            
            exists = cursor.fetchone()[0]
            
            if not exists:
                # Ajouter la colonne
                cursor.execute("""
                    ALTER TABLE vision.vision_realisation_statut 
                    ADD COLUMN niveau character varying(255);
                """)
                self.stdout.write(
                    self.style.SUCCESS('✓ Colonne "niveau" ajoutée avec succès à vision_realisation_statut')
                )
            else:
                self.stdout.write(
                    self.style.WARNING('⚠ La colonne "niveau" existe déjà dans vision_realisation_statut')
                )
