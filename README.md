# Monferrato Digitale, nuovo sito

Sito statico: la cartella `sito/` è già pronta così com'è, non serve compilare nulla.

- **Pubblicazione:** ogni modifica su `main` va online da sola con GitHub Pages
  (`.github/workflows/pubblica.yml`). Una volta sola: Settings > Pages > Source: GitHub Actions.
- **Modificare i testi:** cambiare i file in `src/pagine/`, poi `python3 src/build.py`.
- **Provarlo sul computer:** `python3 -m http.server -d sito 8000`, poi aprire http://localhost:8000
- **Dominio ufficiale:** www.monferratodigitale.cloud mostra ancora il vecchio sito WordPress.
  Per il passaggio: togliere il passo `noindex` dal workflow e cambiare il DNS, oppure caricare
  il contenuto di `sito/` sull'hosting. I redirect in `.htaccess` funzionano solo su Apache,
  non su GitHub Pages.
