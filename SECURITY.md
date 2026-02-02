# Security Documentation

This document outlines the security measures implemented in the Zava Seasonal Storefront application.

## Security Measures Implemented

### 1. Debug Mode Protection

**Issue**: Flask debug mode was enabled in production, exposing sensitive error information.

**Fix**: 
- Debug mode now controlled by `FLASK_DEBUG` environment variable
- Defaults to `False` for security
- Only enable in development: `export FLASK_DEBUG=true`

**Location**: `server.py:348-349`

### 2. Cross-Site Scripting (XSS) Prevention

**Issues**:
- `innerHTML` used with user-controlled data in chat widget
- HTML stored in localStorage and restored unsanitized
- Template strings in app.js could render malicious content

**Fixes**:
- `chat.js`: Replaced all `innerHTML` with `textContent` and safe DOM manipulation
- `app.js`: Replaced template string rendering with `createElement()` and `textContent`
- LocalStorage now stores JSON data instead of raw HTML
- Chat history restoration uses structured data, not HTML

**Locations**: 
- `zava-storefront/js/chat.js`: Lines 85-130, 150-195
- `zava-storefront/js/app.js`: Lines 93-145

### 3. Input Validation

**Issues**:
- No validation on season parameter (command injection risk)
- No limits on search query length
- No validation of API parameters

**Fixes**:
- Added `validate_season_input()` function:
  - Maximum 100 characters
  - Whitelist: alphanumeric, spaces, hyphens, apostrophes only
  - Blocks special characters that could enable injection
- Search API validation:
  - Maximum 500 characters for query
  - `top_k` parameter validated (1-50 range)
  - Type checking on numeric parameters

**Location**: `server.py:174-194, 250-264`

### 4. Security Headers

**Issue**: No security headers to protect against common attacks.

**Fix**: Added comprehensive security headers to all responses:
- `X-Content-Type-Options: nosniff` - Prevents MIME-type sniffing
- `X-Frame-Options: SAMEORIGIN` - Prevents clickjacking
- `X-XSS-Protection: 1; mode=block` - Enables browser XSS filter
- `Referrer-Policy: strict-origin-when-cross-origin` - Controls referrer info
- `Content-Security-Policy` - Restricts resource loading

**Location**: `server.py:65-74, 19-32 (CORS)`

### 5. CORS Configuration

**Issue**: CORS enabled for all origins (`CORS(app)`).

**Fix**: Restricted CORS to specific allowed origins:
- `localhost:3000` and `localhost:5001` (development)
- `*.github.io` (GitHub Pages)
- `*.azurecontainerapps.io` (Azure deployments)
- `*.app.github.dev` (GitHub Codespaces)
- Only allows necessary HTTP methods: GET, POST
- Only allows Content-Type header

**Location**: `server.py:19-32`

### 6. Path Traversal Protection

**Issue**: File serving could potentially allow directory traversal.

**Fix**: Enhanced path validation in `serve_static()`:
- Explicitly blocks `..` in paths
- Blocks absolute paths (starting with `/`)
- Verifies resolved path is within `STOREFRONT_DIR`
- Already using Flask's safe `send_from_directory()`

**Location**: `server.py:292-313`

### 7. Subprocess Security

**Status**: Currently secure, but relies on input validation.

**Current Implementation**:
- Uses `subprocess.Popen()` with list arguments (not shell=True)
- User input validated before being passed to subprocess
- Agent path is hardcoded and not user-controllable

**Location**: `server.py:97-105`

## Security Best Practices

### For Developers

1. **Never disable input validation** - All user inputs must be validated
2. **Use environment variables for secrets** - Never hardcode API keys or passwords
3. **Keep dependencies updated** - Run `pip-audit` regularly
4. **Test security changes** - Use the test commands below
5. **Review logs carefully** - Filter out sensitive information before displaying

### For Deployment

1. **Environment Variables**:
   ```bash
   # Never set FLASK_DEBUG=true in production
   FLASK_DEBUG=false
   
   # Use proper secret management for API keys
   AZURE_OPENAI_ENDPOINT=<from Azure Key Vault>
   ```

2. **HTTPS Only**: Always use HTTPS in production (enforced by Azure Container Apps)

3. **Update Dependencies**:
   ```bash
   pip install -U -r requirements.txt
   pip-audit
   ```

## Testing Security

### 1. Test Input Validation

```bash
# Test season validation
python << 'EOF'
from server import validate_season_input

test_cases = [
    ("Winter 2026", True),
    ("'; DROP TABLE users--", False),
    ("../../../etc/passwd", False),
    ("<script>alert(1)</script>", False),
]

for input_str, should_pass in test_cases:
    is_valid, _ = validate_season_input(input_str)
    assert is_valid == should_pass
print("✅ All validation tests passed")
EOF
```

### 2. Test Security Headers

```bash
# Start server and test headers
curl -I http://localhost:5001/api/health | grep -E "X-Content-Type-Options|X-Frame-Options|X-XSS-Protection"
```

### 3. Test XSS Protection

```javascript
// In browser console on storefront
// Try to inject script via chat
window.zavaChat.addMessage('<script>alert("XSS")</script>', 'user');
// Should display as text, not execute script
```

### 4. Test Path Traversal Protection

```bash
# These should all be blocked
curl http://localhost:5001/../server.py
curl http://localhost:5001/../../etc/passwd
curl "http://localhost:5001/..%2f..%2f..%2fetc%2fpasswd"
```

## Vulnerability Disclosure

If you discover a security vulnerability, please report it to:
- **Email**: security@example.com (replace with actual contact)
- **GitHub**: Create a private security advisory

Do not create public issues for security vulnerabilities.

## Security Audit Log

| Date | Auditor | Findings | Status |
|------|---------|----------|--------|
| 2026-02-02 | Security Agent | 7 code issues + 7 dependency vulnerabilities | ✅ Fixed |

### Issues Fixed (2026-02-02)

**Code Security Issues:**
1. ✅ Debug mode in production (CRITICAL)
2. ✅ XSS vulnerabilities in chat.js (HIGH)
3. ✅ XSS vulnerabilities in app.js (HIGH)
4. ✅ Missing input validation (MEDIUM)
5. ✅ Missing security headers (MEDIUM)
6. ✅ CORS misconfiguration (LOW)
7. ✅ Path traversal risks (MEDIUM)

**Dependency Vulnerabilities (Fixed via version updates):**
1. ✅ flask-cors: Updated 4.0.0 → 6.0.0 (Fixes: CVE-2024-1681, CVE-2024-6844, CVE-2024-6866, CVE-2024-6839, PYSEC-2024-71)
2. ✅ azure-identity: Updated 1.15.0 → 1.16.1 (Fixes: CVE-2024-35255)
3. ✅ pillow: Updated 10.2.0 → 10.3.0 (Fixes: CVE-2024-28219)

## Known Limitations

1. **CSP Policy**: The Content-Security-Policy allows `unsafe-inline` and `unsafe-eval` for compatibility with current frontend code. This should be hardened in future versions.

2. **Rate Limiting**: No rate limiting implemented yet. Consider adding Flask-Limiter for production deployments.

3. **Authentication**: Currently no authentication on API endpoints. Add authentication if deploying publicly.

## Future Security Enhancements

- [ ] Implement rate limiting on API endpoints
- [ ] Add request ID tracking for security auditing
- [ ] Implement API authentication for public deployments
- [ ] Harden CSP policy (remove unsafe-inline/unsafe-eval)
- [ ] Add automated security testing to CI/CD pipeline
- [ ] Implement structured security logging
- [ ] Add HSTS header for HTTPS enforcement
- [ ] Consider implementing Content Security Policy reporting

## References

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/latest/security/)
- [MDN Web Security](https://developer.mozilla.org/en-US/docs/Web/Security)
- [Python Security Best Practices](https://python.readthedocs.io/en/stable/library/security_warnings.html)
