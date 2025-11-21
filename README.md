# EcoTrack

EcoTrack est un service API complet développé avec **FastAPI** pour le suivi d’indicateurs environnementaux locaux : qualité de l’air, émissions de CO2 estimées, consommation énergétique, et collecte des déchets.

Le projet met en pratique les notions vues en cours : routage, validation **Pydantic**, authentification **JWT**, gestion des rôles, **ORM SQLAlchemy**, ingestion de données externes, tests et bonnes pratiques d’ingénierie.

---

## Objectifs pédagogiques

* Concevoir et implémenter une API REST maintenable et testée avec FastAPI.
* Implémenter l’authentification par JWT et la gestion des rôles (**user**, **admin**).
* Mettre en place des scripts d’ingestion de données externes et CSV.
* Utiliser un ORM (SQLAlchemy) pour modéliser la base de données et gérer les migrations.
* Exposer des endpoints de consultation, de recherche filtrée, et de statistiques.

---

## Thématique

Suivi d’indicateurs environnementaux par zone : ville, code postal ou zone géographique. L’API agrège des séries temporelles d’indicateurs et fournit des endpoints pour analyses et visualisations.

---

## Sources de données

Le projet intègre plusieurs sources externes :

1. **API OpenAQ** – qualité de l’air

   * URL : `https://api.openaq.org/v3/`
   * Format : JSON
   * Limitation : quota, certaines villes peuvent ne pas avoir de postal code
   * Dossier source : `data/pre_convert`
   * Dossier destination (après conversion) : `data/post_convert`

2. **Fichiers CSV open-data** – import via endpoint `/upload_csv`

   * Format attendu pour l’API :

```csv
type,value,unit,timestamp,postal_code,source
pm25,12,µg/m3,2024-01-01T10:00:00,75001,OpenAQ
co2,200,ppm,2024-01-02T10:00:00,75001,OpenAQ
```

Chaque source doit documenter URL, format, fréquence et limitations.

---

## Fonctionnalités principales

### Authentification et sécurité

* Inscription publique et connexion via JWT
* Rôles : `user` (lecture), `admin` (CRUD complet)
* Protection des routes via dépendances FastAPI

### Gestion des utilisateurs (Admin)

* CRUD complet : création, liste paginée, activation/désactivation, modification des rôles

### Entités principales

* **Indicateur** : `id`, `source`, `type`, `value`, `unit`, `timestamp`, `zoneId`, `metadata`
* **Zone** : `id`, `name`, `geom` (optionnel), `postal_code`
* **Source** : métadonnées d’origine

Routes CRUD avec validation et gestion d’erreurs pour chaque entité.

### Recherche, filtres et pagination

* Filtrage par plage de dates, zone ou type d’indicateur
* Pagination (`skip`, `limit`)
* Tri et recherche textuelle si pertinent

### Statistiques et agrégations

* Exemples d’endpoints :

  * `/stats/air/averages?from=yyyy-mm-dd&to=yyyy-mm-dd&zone=...`
  * `/stats/co2/trend?zone=...&period=monthly`

Résultats prêts à être consommés par des applications front ou dashboards.

---

## Scripts d’ingestion

### Ingestion OpenAQ

* Récupère les mesures depuis l’API OpenAQ v3
* Convertit les données en format compatible avec `/upload_csv`
* Insère les données directement dans la base de données

### Conversion CSV

* Lit tous les fichiers CSV du dossier `data/pre_convert`
* Convertit au format `type,value,unit,timestamp,postal_code,source`
* Écrit les fichiers convertis dans `data/post_convert`

---

## Installation et exécution

1. Cloner le projet :

```bash
git clone https://github.com/qle107/Projet_API-EcoTrack_API_FastAPI.git
```

2. Installer les dépendances :

```bash
pip install -r requirements.txt
```

3. Configurer la base de données dans `app/core/config.py`


4. Démarrer le serveur FastAPI :

```bash
uvicorn app.main:app --reload
```

---

## Endpoints principaux

* **Auth** : `/auth/signup`, `/auth/login`
* **Users** : `/users/` (CRUD, admin only)
* **Indicators** : `/indicators/` (CRUD, filtrage, pagination)
* **Zones** : `/zones/`
* **Sources** : `/sources/`
* **CSV Upload** : `/upload_csv`
* **Stats** : `/stats/air/averages`, `/stats/co2/trend`

---

## Notes

* Pour importer vos données OpenAQ CSV, placez-les dans `data/pre_convert`, le script `convert_csv.py` se charge de créer les fichiers convertis dans `data/post_convert`.
* Assurez-vous que les zones (codes postaux) sont présentes dans la base ou seront créées automatiquement.
* Les sources sont créées automatiquement si elles n’existent pas.
