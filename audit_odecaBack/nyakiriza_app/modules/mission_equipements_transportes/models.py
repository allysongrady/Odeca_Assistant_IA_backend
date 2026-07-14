from django.db import models
from nyakiriza_app.modules.mission_logistique.models import MissionLogistique
from nyakiriza_app.modules.equipements.models import equipements


class MissionEquipementsTransportes(models.Model):
    mission_equipement_id = models.AutoField(primary_key=True, db_column='mission_equipement_id')
    mission_logistique_id = models.ForeignKey(MissionLogistique, on_delete=models.CASCADE, db_column='mission_logistique_id', related_name='equipements_transportes')
    equipement_id = models.ForeignKey(equipements, on_delete=models.PROTECT, db_column='equipement_id', related_name='missions_transport')
    kit_number = models.CharField(max_length=100, null=True, blank=True, db_column='kit_number')
    quantite = models.IntegerField(db_column='quantite')

    class Meta:
        db_table = '"nyakiriza"."mission_equipements_transportes"'
        managed = False

    def __str__(self):
        return f"Mission {self.mission_logistique_id} - Equipement {self.equipement_id} - Qté: {self.quantite}"
