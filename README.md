# HR Management Platform

Educational Django REST Framework and React/TypeScript application. Use fictional records only. The API requires active staff accounts for all HR resources. Registration never grants staff access; use the local Django administrator to provision trusted demo accounts. Logout revokes the API token.

## Local setup

```bash
cd RH_Management/RH
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver 127.0.0.1:8000
```

In a second terminal, from React-Web/my-hr-management-app, run npm ci and npm run dev. The API runs on port 8000, frontend on 5173. Set DJANGO_SECRET_KEY privately for non-demo use.

CI checks migrations and API tests covering staff access, registration, token revocation, basic employee/department creation and validation. Frontend CI builds the Vite bundle, not a full TypeScript check or browser test. Historical UI and image workflows remain unverified; public media serving is disabled. SQLite is the local demo database. Production security, fine-grained HR roles and legacy frontend dependency review remain outside this limited demo.

## Verified revision

Both CI jobs passed: clean SQLite migrations, five API tests and Vite bundle build. The logout API is verified; the historical frontend logout flow is not. [CI evidence](https://github.com/aminegumi/hr-management-platform/actions/runs/48357158751) · [Merged PR #3](https://github.com/aminegumi/hr-management-platform/pull/3).
