from django.db import models
from django.utils import timezone


class MeteoCommunautaireRole(models.Model):
    class RoleGroup(models.TextChoices):
        SURVEILLANCE = "SURVEILLANCE", "Surveillance"
        DECISION = "DECISION", "Décision"
        DIFFUSION = "DIFFUSION", "Diffusion"
        RESPONSE = "RESPONSE", "Réponse"
        SUPPORT = "SUPPORT", "Support"

    role_id = models.AutoField(primary_key=True)

    role_code = models.CharField(
        max_length=50,
        unique=True,
        help_text="Code stable du rôle (ex: COMMUNITY_RELAY, TEAM_LEAD)"
    )

    role_name = models.CharField(
        max_length=120,
        help_text="Nom lisible du rôle"
    )

    role_group = models.CharField(
        max_length=40,
        choices=RoleGroup.choices,
        default=RoleGroup.RESPONSE,
        help_text="Groupe fonctionnel EWS4All"
    )

    escalation_level = models.SmallIntegerField(
        null=True,
        blank=True,
        help_text="Niveau d'escalade (1 = local, 5 = national)"
    )

    decision_power = models.BooleanField(
        default=False,
        help_text="Indique si ce rôle peut valider/prendre des décisions"
    )

    is_active = models.BooleanField(
        default=True,
        db_index=True
    )

    created_at = models.DateTimeField(
        default=timezone.now,
        db_column="created_at"
    )

    class Meta:
        db_table = "meteo_communautaire_roles"
        managed = False  # IMPORTANT: table déjà créée en SQL

    def __str__(self):
        return f"{self.role_name} ({self.role_code})"
