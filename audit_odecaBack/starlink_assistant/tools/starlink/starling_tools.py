from typing import Any


from langchain.tools import tool

from assistant_ai.core.interfaces import BaseTool
from assistant_ai.domains.starlink.services import StarlinkService


@tool
def list_starlink_plans() -> str:

    """
        Consulte les données pour obtenir la liste des forfaits Starlink et leurs prix en BIF.
        Utilise cet outil si l'utilisateur demande les prix ou les forfaits disponibles.
    """
    
    service = StarlinkService()
    plans = service.get_plans()
    
    if not plans:
        return "Aucun forfait Starlink trouvé."
    
    return str(plans)


# class ListStarlinkPlansTool(BaseTool):
#     name = "list_starlink_plans"
#     description = (
#         "Lists Starlink plans available in the configured data source."
#     )

#     def __init__(
#         self,
#         service: StarlinkService | None = None,
#     ) -> None:
#         self.service = service or StarlinkService()

#     def execute(self, **kwargs: Any) -> dict[str, Any]:
#         plans = self.service.get_plans()

#         return {
#             "plans": [
#                 {
#                     "name": plan.name,
#                     "monthly_price": plan.monthly_price,
#                     "currency": plan.currency,
#                     "description": plan.description,
#                 }
#                 for plan in plans
#             ],
#             "count": len(plans),
#         }