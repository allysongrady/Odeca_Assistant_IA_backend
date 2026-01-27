# Module Starlink Client Kit Abonnement

Ce module gère les associations entre les clients Starlink, leurs kits et leurs abonnements.

## Modèle

### StarlinkClientKitAbonnement

Représente l'association entre un client, son kit et son abonnement.

**Champs :**
- `id` : Identifiant unique (auto-généré)
- `code_client` : Code du client (optionnel)
- `service_line` : Ligne de service (optionnel)
- `site` : Site du client (optionnel)
- `type_kit` : Référence vers le type de kit (ForeignKey vers StarlinkTypeKit)
- `type_abonnement` : Référence vers le type d'abonnement (ForeignKey vers StarlinkTypeAbonnement)

## API Endpoints

### Base URL: `/api/starlink_client_kit_abonnement/`

- **GET** `/` - Liste tous les clients kit abonnement
- **POST** `/` - Crée un nouveau client kit abonnement
- **GET** `/{id}/` - Récupère un client kit abonnement spécifique
- **PUT** `/{id}/` - Met à jour un client kit abonnement
- **PATCH** `/{id}/` - Met à jour partiellement un client kit abonnement
- **DELETE** `/{id}/` - Supprime un client kit abonnement

## Filtres disponibles

- `code_client` : Filtrage par code client (recherche partielle)
- `service_line` : Filtrage par ligne de service (recherche partielle)
- `site` : Filtrage par site (recherche partielle)
- `type_kit` : Filtrage par type de kit (ID exact)
- `type_abonnement` : Filtrage par type d'abonnement (ID exact)

## Recherche

La recherche textuelle est disponible sur les champs :
- `code_client`
- `service_line`
- `site`

## Exemple d'utilisation

```python
# Créer un nouveau client kit abonnement
data = {
    "code_client": "CLI001",
    "service_line": "SL001",
    "site": "Site Principal",
    "type_kit": 1,
    "type_abonnement": 1
}

# Filtrer par code client
GET /api/starlink_client_kit_abonnement/?code_client=CLI001

# Recherche textuelle
GET /api/starlink_client_kit_abonnement/?search=Site Principal
```