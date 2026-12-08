# HR Management Platform

Full-stack human resources management project with Django REST Framework and a React/TypeScript frontend.

## Components
- RH_Management/RH/: employee, recruitment and user modules, Django models and API views.
- React-Web/my-hr-management-app/: React, TypeScript, Vite, UI components and Axios.

## Development
Use the backend [requirements file](RH_Management/RH/requirements.txt) and frontend [package manifest](React-Web/my-hr-management-app/package.json). Configure the database and VITE_API_BASE_URL for a local development instance. The Vite frontend exposes client-side configuration, so never put secrets in VITE variables.

Suggested starting commands, subject to clean-environment verification: install backend dependencies in a virtual environment, run Django migrations and manage.py runserver; install frontend dependencies and run npm run dev from the frontend directory.

## Next steps
Validate a clean setup, document API endpoints and user roles, exclude generated Python files, review dependency vulnerabilities, and use synthetic demo data only.
