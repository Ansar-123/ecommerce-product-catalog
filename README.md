## Project Structure

The project is organized into separate files based on their responsibilities.

- `app/main.py` - Starts the FastAPI application and connects the routes.
- `app/database.py` - Handles the SQLite database connection and SQLAlchemy setup.
- `app/auth.py` - Handles API key authentication.
- `app/models/product.py` - Contains the SQLAlchemy Product model.
- `app/schemas/product.py` - Contains Pydantic schemas for request and response validation.
- `app/controllers/product_controller.py` - Contains the CRUD operations for products.
- `app/routes/product_routes.py` - Defines the product API endpoints.
- `.env` - Stores the API key.
- `.gitignore` - Contains files that should not be uploaded to GitHub.
- `requirements.txt` - Lists the Python packages required to run the project.