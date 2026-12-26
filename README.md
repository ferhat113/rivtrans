# RivTrans express — site vitrine Django

Site vitrine de **RivTrans express** (SARL — transport routier de marchandises, véhicule 4 m³ / 650 kg, Peymeinade — 06, est du Var, France entière).

## Contenu
- Pages publiques : accueil, à propos, services, contact (formulaire de demande / devis), mentions légales.
- Logo cliquable dans la barre du haut : retour à la page d'accueil.
- Barre du haut et pied de page en bleu.
- Formulaire de contact : champs obligatoires marqués d'un `*` (Nom, Prénom, Téléphone, E-mail, Adresse d'enlèvement, Adresse de livraison, Date de livraison), texte d'aide dans chaque champ, choix de la prestation (Transport express, Tournée régulière, Messagerie et distribution, Petit déménagement, Location avec chauffeur, Autres).
- Les demandes sont enregistrées en base (Django Admin → « Demandes de contact ») et notifiées par e-mail à `Rivtransexpress06@gmail.com`.
- La partie « suivi de colis » a été retirée.

---

## 1. Lancer sur AWS (ou n’importe quel serveur) **sans domaine** (HTTP, port 8000)

C’est le mode recommandé tant que vous n’avez pas de nom de domaine. Le site est accessible via `http://localhost:8000` sur l’instance et via `http://VOTRE_IP_PUBLIQUE:8000` depuis l’extérieur.

### Prérequis sur l’instance EC2 (Amazon Linux / Ubuntu)
```bash
# Docker + Compose (exemple Ubuntu)
sudo apt update
sudo apt install -y docker.io docker-compose-v2
sudo systemctl enable --now docker
sudo usermod -aG docker $USER   # puis déconnectez/reconnectez-vous
```

### Configuration
1. Décompressez le zip et entrez dans le dossier :
   ```bash
   unzip rivtrans-express.zip
   cd rivtrans-express
   ```
2. Un fichier `.env` prêt à l’emploi est déjà fourni. **Modifiez-le** :
   - Ajoutez votre IP publique EC2 (ou Elastic IP) dans `DJANGO_ALLOWED_HOSTS` :
     ```env
     DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,3.250.123.45
     ```
   - Changez `DJANGO_SECRET_KEY` et `POSTGRES_PASSWORD` si vous voulez (des valeurs robustes sont déjà présentes).
3. Ouvrez le **Security Group** de l’instance :
   - Inbound rule : TCP **8000** depuis votre IP (ou `0.0.0.0/0` pour un test rapide).

### Lancer
```bash
docker compose up --build -d
```

Créer le compte administrateur :
```bash
docker compose exec web python manage.py createsuperuser
```

- Site : `http://VOTRE_IP:8000`
- Admin : `http://VOTRE_IP:8000/admin/`

Arrêter :
```bash
docker compose down
```

Réinitialiser complètement la base (si besoin) :
```bash
docker compose down -v
```

---

## 2. Lancer en local sur votre PC (développement)

1. Installer Docker Desktop (Windows/macOS) ou Docker Engine + Compose (Linux).
2. Copier `.env.example` vers `.env` (ou utiliser le `.env` fourni).
3. Exécuter :
   ```bash
   docker compose up --build
   ```
4. Ouvrir http://localhost:8000
5. Créer le superuser :
   ```bash
   docker compose exec web python manage.py createsuperuser
   ```

---

## 3. Quand vous aurez un domaine (production HTTPS avec Caddy)

Architecture : **Caddy (80/443) → Gunicorn (Django) → PostgreSQL**.  
Seul Caddy est exposé ; Django et PostgreSQL restent internes.

### Changements à faire dans `.env`
```env
DOMAIN=www.votre-domaine.fr
DJANGO_DEBUG=False
DJANGO_SECRET_KEY=<générez une nouvelle clé longue>
DJANGO_ALLOWED_HOSTS=www.votre-domaine.fr,votre-domaine.fr
DJANGO_CSRF_TRUSTED_ORIGINS=https://www.votre-domaine.fr,https://votre-domaine.fr
DJANGO_ADMIN_URL=gestion-a8f3k2x9/          # changez le chemin admin
POSTGRES_PASSWORD=<mot de passe très robuste>
# Optionnel mais recommandé pour les mails :
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=Rivtransexpress06@gmail.com
EMAIL_HOST_PASSWORD=<mot de passe d'application Google>
```

Générer une clé secrète :
```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

### DNS et firewall
1. Pointez les enregistrements **A** (et éventuellement **AAAA**) de `votre-domaine.fr` et `www.votre-domaine.fr` vers l’IP publique de l’instance.
2. Ouvrez les ports **80** et **443** dans le Security Group (et fermez le 8000 si vous ne l’utilisez plus).

### Lancer la stack production
```bash
docker compose -f docker-compose.prod.yml up -d --build
docker compose -f docker-compose.prod.yml exec web python manage.py createsuperuser
```

Caddy obtient et renouvelle automatiquement le certificat Let’s Encrypt, redirige HTTP → HTTPS et transmet les en-têtes réels à Django.

Test local de la stack prod (certificat interne, avertissement navigateur normal) :
```env
DOMAIN=localhost
```

Le fichier `caddy/Caddyfile` contient un exemple commenté pour restreindre l’admin à certaines IP.

---

## Informations de l’entreprise
Elles sont définies par défaut dans `website/context_processors.py` et modifiables via `.env` (`COMPANY_*`).

## E-mails
Sans `EMAIL_HOST`, les notifications s’affichent dans la console du conteneur.  
Pour Gmail, renseignez `EMAIL_HOST=smtp.gmail.com`, `EMAIL_HOST_USER` et un **mot de passe d’application** Google.

## Sécurité intégrée
- **Clé secrète** : si `DJANGO_DEBUG=False`, le site refuse de démarrer sans `DJANGO_SECRET_KEY` robuste (≥ 40 caractères, pas la valeur d’exemple).
- **Limitation du formulaire de contact** : 5 demandes valides par IP et par heure (`CONTACT_RATE_LIMIT` / `CONTACT_RATE_WINDOW`) + honeypot anti-robots.
- **Bootstrap hébergé localement** (aucun CDN externe).
- **En-têtes de sécurité** (HSTS, CSP stricte, etc.) activés dès que `DEBUG=False`.
- **URL d’administration** configurable (`DJANGO_ADMIN_URL`).
- Tests : `docker compose exec web python manage.py test`.

## Reste à votre charge
- Mot de passe fort pour le compte administrateur (+ restriction IP dans Caddy ou django-axes).
- RGPD : durée de conservation des demandes, accès admin limité.
- Sauvegardes régulières de PostgreSQL, mises à jour des dépendances, `chmod 600 .env`.
- Ne jamais committer ou publier le fichier `.env`.
