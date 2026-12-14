# Order Management Software Guide — Streamlit App

A clean, neutral article experience about **order management software**, with simple original order-fulfilment artwork and a restrained editorial layout. The page has no branded hero image and the Streamlit footer is hidden.

## Files
- `app.py` — Streamlit app entrypoint.
- `article.md` — full article content.
- `order-management-illustration.png` — simple generic order-to-fulfilment illustration.
- `index.html` — standalone HTML file containing the requested Google site-verification meta tag.
- `requirements.txt` — Streamlit dependency.

## Deploy
1. Upload the contents of this folder to a GitHub repository.
2. Open https://share.streamlit.io/ and sign in.
3. Create an app, select the repository and branch, and set the entrypoint to `app.py`.
4. Deploy.

**Google verification note:** Streamlit Community Cloud does not automatically use this standalone `index.html` as the app's page head. The meta tag must be present in the actual HTML of the property being verified; this file alone will not verify a `*.streamlit.app` URL.
