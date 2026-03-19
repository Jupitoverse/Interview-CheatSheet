# Flask – Interview Guide (45+ Q&A)

---

## Quick Reference

| Concept | One-Liner |
|---------|-----------|
| Route | Maps URL + methods to view function |
| Blueprint | Modular route grouping; reusable |
| Application factory | `create_app()` pattern; testable |
| WSGI | Sync Python web interface; Gunicorn |
| CORS | Cross-Origin Resource Sharing; browser security |

---

## Top 50 Interview Q&A – Flask

Q1: What is Flask?
> "Flask is a lightweight WSGI web framework for Python. It provides routing, request/response handling, templating (Jinja2), and extensions for DB, auth, etc. It's minimal by design—you add what you need. I've used it for REST APIs and internal tools."

Q2: What is a route and how do you define one?
> "A route maps a URL path and HTTP method to a Python function. You use the @app.route decorator: @app.route('/api/users', methods=['GET','POST']). The function receives the request and returns a response. Default method is GET only."

Q3: What is the difference between GET and POST?
> "GET is idempotent and fetches data; parameters in URL. POST sends data in the body; used for creating or mutating resources. For REST, GET for read, POST for create, PUT/PATCH for update, DELETE for delete. Browsers cache GET; POST is not cached."

Q4: How do you get query parameters vs JSON body?
> "Query parameters: request.args.get('key') or request.args['key']—from the URL ?key=value. JSON body: request.get_json() which returns a dict or None. request.get_json() raises 400 if Content-Type isn't JSON or body is invalid, unless you pass silent=True."

Q5: What is request.get_json() and what does it return?
> "It parses the request body as JSON and returns a Python dict. Returns None if body is empty or invalid, unless force=True. By default, if Content-Type isn't application/json it returns None. Use it for API endpoints that accept JSON."

Q6: What are request.args, request.form, and request.files?
> "request.args: query string params (ImmutableMultiDict). request.form: form data from POST (e.g. form-urlencoded, multipart). request.files: uploaded files in multipart forms. Each has .get() for safe access."

Q7: How do you return JSON from Flask?
> "Use jsonify(dict)—it sets Content-Type to application/json and serializes the dict. For status: return jsonify({'error': 'Not found'}), 404. Or use make_response(jsonify(data), 201)."

Q8: What is the Application Factory pattern and why use it?
> "A function create_app() that creates and configures the Flask app, then returns it. Benefits: multiple app instances for testing; avoid circular imports; config by environment; register blueprints conditionally. Essential for larger apps and testing."

Q9: What are Blueprints?
> "Blueprints modularize the app. Each has its own routes, optional static/templates. You create with Blueprint('api', __name__), add routes to it, then register with app.register_blueprint(api_bp, url_prefix='/api'). Good for separating auth, API v1/v2, admin."

Q10: How do you structure a large Flask application?
> "Use application factory (create_app), blueprints per feature (auth_bp, users_bp, api_bp), a config module (DevelopmentConfig, ProductionConfig), and separate modules for models, services, utils. Keep routes thin—delegate to service layer."

Q11: What is the difference between g and session?
> "g is request-scoped—only exists for the current request; use for request-local data like current user or DB connection. session persists across requests via an encrypted cookie; use for login state, flash messages. session is server-side in production with session interface."

Q12: How do you handle authentication in Flask?
> "Typically JWT or session-based. For JWT: validate token in a decorator or before_request, set g.user. For session: use Flask-Login—login_user(), logout_user(), @login_required. Store hashed passwords (bcrypt); never plain text."

Q13: What is CORS and how do you handle it?
> "Cross-Origin Resource Sharing. Browsers block cross-origin requests unless the server allows. In Flask, use Flask-CORS: CORS(app) or CORS(app, origins=['https://frontend.com']). In production, restrict to known origins; don't use origins='*'."

Q14: How do you run Flask in production?
> "Never use the built-in dev server. Use a production WSGI server like Gunicorn or uWSGI: gunicorn -w 4 -b 0.0.0.0:8000 'app:create_app()'. Put Nginx as reverse proxy for static files, SSL, load balancing. Set FLASK_ENV=production."

Q15: What is WSGI?
> "Web Server Gateway Interface—the standard for Python web apps to talk to web servers. It's a sync, callable interface: app(env, start_response). Gunicorn, uWSGI, and Nginx + uWSGI all use WSGI. Flask apps are WSGI callables."

Q16: What is Gunicorn and how does it work?
> "A production WSGI server. Uses prefork: a master process forks worker processes. Each worker handles one request at a time (sync). -w sets workers; rule of thumb: 2–4 × CPU cores. Use --timeout for long requests."

Q17: Flask vs FastAPI—when would you choose Flask?
> "Flask when: team knows Flask, simple sync API, no need for auto-docs or native async. FastAPI when: need async, auto OpenAPI docs, Pydantic validation, or high throughput. Flask is mature and has a huge ecosystem."

Q18: How do you handle errors and exceptions?
> "Use @app.errorhandler(404) or @app.errorhandler(Exception). Return jsonify({'error': '...'}), status_code. For APIs, use consistent error format. Can also use blueprints' errorhandler for blueprint-specific errors."

Q19: What is url_for and why use it?
> "Generates URLs from endpoint name: url_for('user_profile', user_id=1) → /user/1. Benefits: refactor URLs without breaking links; handles query params; works with blueprints. Use in redirects and templates."

Q20: How do you pass data to templates?
> "return render_template('page.html', user=user, items=items). In template, {{ user.name }}, {% for i in items %}. Jinja2 supports inheritance (extends, block), includes, filters, macros."

Q21: What is a before_request hook?
> "A function run before each request. Use for: load current user, open DB connection, rate limiting. Register with @app.before_request. If it returns a response, the view is skipped. Use after_request for response modification."

Q22: How do you use environment variables for config?
> "os.environ.get('DATABASE_URL') or use a config class with from_object(). Never commit secrets. Use python-dotenv for local .env. In production, set via env or secrets manager."

Q23: What is the difference between jsonify and json.dumps?
> "jsonify sets Content-Type to application/json and handles Response object. json.dumps just returns a string—you'd need to set headers manually. For APIs, use jsonify for consistency."

Q24: How do you validate request data in Flask?
> "Manually: check request.get_json(), validate keys and types, return 400 if invalid. Or use Marshmallow, Pydantic, or Flask-RESTX for schema validation. FastAPI has this built-in with Pydantic."

Q25: What is Flask's debug mode and why avoid it in production?
> "Debug mode enables reloader and interactive debugger. The debugger allows arbitrary code execution—major security risk if exposed. Never use in production. Use FLASK_ENV=development locally only."

Q26: How do you handle file uploads?
> "request.files['file'] gives a FileStorage object. Save with file.save(path). Validate: file size, extension, MIME type. Use werkzeug.secure_filename() for safe filenames. Consider streaming for large files."

Q27: What is a 404 handler?
> "@app.errorhandler(404) def not_found(e): return jsonify({'error':'Not found'}), 404. Handles when no route matches. For APIs, return JSON. For web apps, you might render a template."

Q28: How do you implement rate limiting?
> "Use Flask-Limiter: @limiter.limit('100/hour'). It uses a storage backend (Redis for distributed). Or implement manually: store request count per IP in Redis, check before processing. Important for public APIs."

Q29: What is Flask's request context?
> "The request and session are in a context that's active during a request. Outside a request (e.g. in a background task), you need app.app_context() or request_context() to access them. Same for g."

Q30: How do you share a database connection across requests?
> "Use a connection pool (SQLAlchemy does this). Create engine once at startup; sessions are per-request. In before_request: g.db = session; in teardown_request: session.remove(). Or use Flask-SQLAlchemy."

Q31: What is Flask-SQLAlchemy?
> "Integrates SQLAlchemy with Flask. Provides db.Model, db.session, connection lifecycle. Configure with SQLALCHEMY_DATABASE_URI. Handles session per request; use db.session in views."

Q32: How do you test a Flask application?
> "Use Flask test client: app.test_client().get('/api/users'). Use application factory; override config for testing (e.g. test DB). pytest with fixtures for app and client. Mock external services."

Q33: What is the difference between redirect and url_for?
> "redirect(url_for('home')) sends a 302 response with Location header. url_for just returns the URL string. redirect is for sending the user elsewhere; url_for builds the URL."

Q34: How do you handle different environments (dev, staging, prod)?
> "Config classes: DevelopmentConfig, ProductionConfig. Load via env: app.config.from_object(config_map[os.environ.get('FLASK_ENV')]). Different DB URLs, debug, secret keys, CORS origins per env."

Q35: What is a response object?
> "Flask wraps return values in Response. You can use make_response(body, status, headers) for full control. For streaming: Response(generator(), mimetype='text/event-stream')."

Q36: How do you implement API versioning?
> "URL prefix: /api/v1/users. Use a blueprint with url_prefix='/api/v1'. Or header: Accept: application/vnd.api+json;version=1. Or query param. URL prefix is most common and cache-friendly."

Q37: What is Flask's template inheritance?
> "Base template: {% block content %}{% endblock %}. Child: {% extends 'base.html' %} {% block content %}...{% endblock %}. Avoids duplication. Use includes for reusable fragments."

Q38: How do you log in Flask?
> "app.logger.info('message'). Configure in config: level, handlers, format. In production, use structlog or standard logging to JSON for log aggregation. Don't log secrets or PII."

Q39: What is the request lifecycle?
> "Request comes in → before_request hooks → route handler → response → after_request hooks → teardown_request. If before_request returns, handler is skipped. Teardown runs even on exceptions."

Q40: How do you handle database migrations?
> "Flask-Migrate (Alembic): flask db init, flask db migrate, flask db upgrade. Tracks schema changes in version files. Run migrations in CI before deploy. Never edit migrations by hand after they're applied."

Q41: What is the difference between POST and PUT?
> "POST creates a new resource; endpoint typically is the collection (/users). PUT is idempotent replace; endpoint is the resource (/users/1). PATCH is partial update. REST semantics."

Q42: How do you implement pagination?
> "Query params: ?page=2&per_page=20. In SQLAlchemy: .offset((page-1)*per_page).limit(per_page). Return total count, next/prev links. For APIs, include meta: {total, page, per_page}."

Q43: What is content negotiation?
> "Client sends Accept header; server returns appropriate format (JSON, XML, HTML). Flask can check request.accept_mimetypes. For APIs, usually JSON only; Accept: application/json."

Q44: How do you secure a Flask app?
> "HTTPS only; set secure cookie flags; CSRF for forms; validate/sanitize input; parameterized queries (no raw SQL); rate limiting; secrets in env; CORS restricted; no debug in prod."

Q45: What is Flask-RESTful vs plain Flask?
> "Flask-RESTful adds Resource classes, reqparse for args, automatic JSON. Good for REST APIs. Plain Flask is flexible; for simple APIs, many prefer plain Flask or Flask-RESTX. FastAPI is an alternative."

Q46: How do you handle async in Flask?
> "Flask 2+ has async view support: async def my_view(): await something(). Uses asyncio. For heavy async, consider FastAPI or Starlette. Flask's ecosystem is mostly sync."

Q47: What is the Flask context stack?
> "Flask uses a stack for app and request context. Multiple apps can be active (e.g. in testing). push() and pop(). When you're in a request, request and g are on the stack."

Q48: How do you implement health checks?
> "Simple: @app.route('/health') return '', 200. Or check DB: db.session.execute('SELECT 1'). For K8s: liveness (is process alive?) and readiness (can accept traffic? DB connected?)."

Q49: What is middleware in Flask?
> "WSGI middleware wraps the app. Flask doesn't have Django-style middleware; use before_request/after_request or WSGI middleware (e.g. ProxyFix for reverse proxy headers)."

Q50: Describe a production Flask deployment.
> "Gunicorn with multiple workers; Nginx reverse proxy (SSL, static, load balance); app in Docker; DB with connection pooling; Redis for cache/session; logs to stdout/aggregator; health checks; secrets from vault."

---

## Key Talking Points

- Application factory + blueprints for structure.
- Gunicorn (or uWSGI) in production; never dev server.
- CORS, auth (JWT or Flask-Login), rate limiting for APIs.
- Config by environment; secrets from env/vault.
- Use Flask for simplicity; FastAPI when you need async, docs, validation.
