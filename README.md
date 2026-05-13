# Django GraphQL Shop Project

A small Django + Graphene project for managing shops via GraphQL.

## Project Structure

- `manage.py` - Django management command entrypoint.
- `core/` - Django project settings and URL routing.
- `shops/` - Django app containing the shop model, GraphQL schema, and URL config.
- `db.sqlite3` - SQLite database file used by the project.

## What it does

- Defines a `Shop` model in `shops/models.py`.
- Exposes a GraphQL API in `shops/schema.py`.
- Supports querying shops, fetching a single shop by ID, and creating/updating/deleting shops.
- Stores email and phone values as list-friendly fields in the Django model.

## GraphQL Endpoint

The GraphQL endpoint is available at:

```
http://127.0.0.1:8000/graphql
```

GraphiQL is enabled so you can open this URL in your browser and run queries interactively.

## Setup

1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies (if not already installed):

```bash
python -m pip install django graphene-django
```

3. Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser for admin access:

```bash
python manage.py createsuperuser
```

5. Start the development server:

```bash
python manage.py runserver
```

## Checking Graphene Installation

Run:

```bash
python -m pip show graphene
```

To print the installed Graphene version:

```bash
python -c "import graphene; print(graphene.__version__)"
```

## Example GraphQL Operations

### Query all shops

```graphql
query {
  allShops {
    id
    name
    address
    email
    phone
  }
}
```

### Create a new shop

```graphql
mutation {
  createShop(
    name: "Example Shop"
    address: "123 Main St"
    email: ["a@b.com", "c@d.com"]
    phone: ["1234", "5678"]
  ) {
    shop {
      id
      name
      email
      phone
      address
    }
  }
}
```

## Requirements

- Python 3.x
- Django
- Graphene-Django
- Graphene

See `requirements.txt` for specific versions.

## License

This project is licensed under the MIT License.

## Notes

- The project currently uses SQLite via `core/settings.py`.
- The GraphQL schema is imported from `shops/schema.py` and mounted in `shops/urls.py`.
- If you change the model, run `makemigrations` and `migrate` again.
- Use the Django admin at `/admin/` after creating a superuser.

## Important Tips

- Keep your dependencies isolated in a virtual environment.
- Use `python -m pip` to ensure you are using the same Python interpreter as Django.
- For production, switch from SQLite to a proper database such as PostgreSQL.
- If you add new fields or change existing models, always create a new migration.

