# Sources du blog NASSA SALAH

Dossier ignoré par GitHub Pages (il commence par « _ »).

- `posts.py` : les articles en français (un `dict` par article).
- `posts_en.py` : les mêmes articles en anglais ; la clé `fr` donne le slug de l'article français correspondant (liens de langue et hreflang).
- `gen.py` : génère `/blog/` et `/en/blog/`, chaque article, les flux RSS et ajoute le blog à `/sitemap.xml`.
- `blog.css` : le style du blog.

Pour ajouter un article : ajouter un `dict` en tête de `POSTS` dans `posts.py` ET sa traduction anglaise en tête de `posts_en.py` (slug anglais, image d'écran anglaise /assets/bcdfbfa44566.jpg au lieu de /assets/daa8fb9e5a53.jpg, liens vers /en/), puis lancer `python3 _blog/gen.py` depuis la racine du dépôt, vérifier, commit et push.

Règles : français, texte vert foncé et mots dorés, aucune mention d'IA, uniquement des images déjà présentes dans `/assets/` (vraies images de l'appli, aucune fausse capture d'écran).

Noms en anglais : « Le Savant du Jour » se dit « Savant of the Day » (jamais « Scholar of the Day »).
