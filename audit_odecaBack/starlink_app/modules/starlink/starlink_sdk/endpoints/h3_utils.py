# import h3

# def h3_to_lat_lng(h3_cell_id: int | str):
#     """
#     Convertit un H3CellId en (latitude, longitude)
#     Retourne (None, None) si invalide
#     """
#     try:
#         if isinstance(h3_cell_id, str):
#             h3_cell_id = int(h3_cell_id)

#         lat, lng = h3.h3_to_geo(h3_cell_id)
#         return lat, lng

#     except Exception:
#         return None, None
