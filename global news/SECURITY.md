# Global Monitor - Security Guide

## Security Improvements Implemented

### 1. **Input Validation & Sanitization**
- Country search queries are limited to 100 characters
- Only alphanumeric characters, spaces, hyphens, and underscores are allowed
- All user inputs are sanitized before processing

### 2. **Security Headers**
The application now includes the following security headers:
- `X-Content-Type-Options: nosniff` - Prevents MIME type sniffing
- `X-Frame-Options: SAMEORIGIN` - Prevents clickjacking attacks
- `X-XSS-Protection: 1; mode=block` - Enables XSS filtering
- `Strict-Transport-Security` - Enforces HTTPS connections

### 3. **Error Handling**
- Custom error pages (404, 500) prevent information leakage
- Detailed error messages are not exposed to users
- Only error types are logged, not full stack traces

### 4. **Debug Mode**
- Debug mode is **disabled** by default
- Only enabled when `FLASK_ENV=development` is set
- Production deployments will never run in debug mode

### 5. **Session Security**
- Secret key is generated using `os.urandom(24)`
- Can be overridden with environment variable `SECRET_KEY`

### 6. **Removed Files**
The following unnecessary files have been removed:
- `main.py` - Old CLI version (not needed for web app)
- `map_utils.py` - Functionality integrated into app.py
- `__pycache__/` - Python cache files

### 7. **XSS Prevention**
- All map popup text is sanitized and length-limited
- Event data is converted to strings and truncated

## Best Practices for Deployment

### Environment Variables
When deploying, set these environment variables:
```bash
FLASK_ENV=production
SECRET_KEY=<your-random-secret-key>
```

### HTTPS
Always deploy behind HTTPS in production. Services like Render and Heroku provide this automatically.

### Rate Limiting
For production, consider adding Flask-Limiter:
```bash
pip install Flask-Limiter
```

### Regular Updates
Keep all dependencies updated:
```bash
pip install --upgrade -r requirements.txt
```

## What's Protected

✅ **Cross-Site Scripting (XSS)** - Input sanitization and output encoding
✅ **SQL Injection** - Not applicable (no database)
✅ **Information Disclosure** - Custom error pages
✅ **Clickjacking** - X-Frame-Options header
✅ **MIME Sniffing** - X-Content-Type-Options header
✅ **Debug Information Leakage** - Debug mode disabled

## Remaining Considerations

⚠️ **Rate Limiting** - Consider adding if experiencing abuse
⚠️ **CORS** - Configure if needed for API access
⚠️ **Authentication** - Add if you need user accounts
⚠️ **HTTPS** - Ensure deployment platform provides SSL/TLS
