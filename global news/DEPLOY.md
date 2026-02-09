# Deployment Guide

## Temporary Access
Your website is currently accessible via a temporary public URL (provided in the chat). This link works only while your computer and the application are running.

## Permanent Deployment
To make your website permanently public (24/7), you should deploy it to a cloud hosting provider. This project is configured for **Render** or **Heroku**.

### Option 1: Deploy to Render (Recommended)
1.  Push this code to a **GitHub repository**.
2.  Sign up at [render.com](https://render.com).
3.  Click **New +** -> **Web Service**.
4.  Connect your GitHub repository.
5.  Render will automatically detect the `requirements.txt` and `Procfile`.
6.  Click **Create Web Service**.

### Option 2: Deploy to Heroku
1.  Install the [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli).
2.  Login: `heroku login`
3.  Create app: `heroku create`
4.  Deploy: `git push heroku main`

### Configuration Files
-   **Procfile**: Tells the cloud server how to run the app (`gunicorn app:app`).
-   **requirements.txt**: Lists all Python dependencies.
