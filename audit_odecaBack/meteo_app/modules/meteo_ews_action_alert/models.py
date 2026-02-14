from django.db import models
from meteo_app.modules.ews_rule.models import ews_rule

class meteo_ews_action_alert(models.Model):
    id_action = models.AutoField(primary_key=True, db_column="id_action")
    desc_action = models.TextField(db_column="desc_action")
    rule_id = models.ForeignKey(
        ews_rule,
        on_delete=models.CASCADE,
        db_column="rule_id",
        related_name="actions"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "meteo_ews_action_alert"

    def __str__(self):
        return f"Action {self.id_action} - Rule {self.rule_id}"