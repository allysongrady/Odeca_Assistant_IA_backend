from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Ajoute le champ statut_id à la table vision_realisation'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Vérifier si la colonne existe déjà
            cursor.execute("""
                SELECT EXISTS (
                    SELECT 1 
                    FROM information_schema.columns 
                    WHERE table_schema = 'vision' 
                    AND table_name = 'vision_realisation' 
                    AND column_name = 'statut_id'
                );
            """)
            
            exists = cursor.fetchone()[0]
            
            if not exists:
                # Ajouter la colonne
                cursor.execute("""
                    ALTER TABLE vision.vision_realisation 
                    ADD COLUMN statut_id smallint DEFAULT 1;
                """)
                self.stdout.write(
                    self.style.SUCCESS('✓ Colonne "statut_id" ajoutée avec succès à vision_realisation')
                )
            else:
                self.stdout.write(
                    self.style.WARNING('⚠ La colonne "statut_id" existe déjà dans vision_realisation')
                )
