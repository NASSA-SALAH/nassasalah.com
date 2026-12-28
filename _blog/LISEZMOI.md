# Sources du blog NASSA SALAH

Dossier ignoré par GitHub Pages (il commence par « _ »).

- `posts.py` : la liste des articles (un `dict` par article).
- `gen.py` : génère `/blog/`, chaque article, `/blog/feed.xml` et ajoute le blog à `/sitemap.xml`.
- `blog.css` : le style du blog.

Pour ajouter un article : ajouter un `dict` en tête de `POSTS` dans `posts.py`, puis lancer `python3 _blog/gen.py` depuis la racine du dépôt, vérifier, commit et push.

Règles : français, texte vert foncé et mots dorés, aucune mention d'IA, uniquement des images déjà présentes dans `/assets/` (vraies images de l'appli, aucune fausse capture d'écran).
