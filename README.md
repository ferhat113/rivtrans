# RivTrans Express — starter Django

Starter de développement pour le site vitrine RivTrans Express.

## Périmètre initial
- Pages publiques : accueil, à propos, services, devis, suivi colis, contact.
- Suivi interne : colis et événements gérés depuis Django Admin.
- Demandes de devis et messages de contact enregistrés en base.
- PostgreSQL dans Docker Compose.

## Lancer en local
1. Installer Docker Desktop (Windows/macOS) ou Docker Engine + Compose (Linux).
2. Copier `.env.example` vers `.env`.
3. Remplacer `DJANGO_SECRET_KEY` et `POSTGRES_PASSWORD` par des valeurs locales robustes.
4. Exécuter :

```bash
docker compose up --build
```

5. Ouvrir http://localhost:8000
6. Créer le compte administrateur dans un second terminal :

```bash
docker compose exec web python manage.py createsuperuser
```

7. Ouvrir http://localhost:8000/admin/

## Important
- Ce dépôt est un socle de développement, pas encore une configuration de production.
- Le `runserver` est utilisé uniquement en local. En production : Gunicorn derrière Nginx, HTTPS, `DEBUG=False`, `ALLOWED_HOSTS` strict, secrets gérés hors du dépôt, sauvegardes et tests de restauration.
- Ne jamais publier `.env` sur GitHub.
- Le formulaire ne possède pas encore de CAPTCHA, de limitation anti-abus ni d'envoi d'e-mail. Ces éléments seront ajoutés et testés avant mise en production.
- En développement, Compose génère les migrations des applications métier au démarrage. Pour un vrai déploiement, les migrations doivent être générées, relues et versionnées dans Git avant la mise en production.
- Les coordonnées de l'entreprise sont volontairement vides jusqu'à confirmation.
- Le domaine `rivtransexpress.com` est une proposition non vérifiée.
# rivtrans
