# VectorShift Backend

A Python backend application for managing pipelines and graph services.

## Project Structure

```
├── main.py                          # Application entry point
├── app/
│   ├── controllers/
│   │   └── pipeline_controller.py  # Pipeline request handlers
│   ├── routers/
│   │   └── pipelines.py            # API route definitions
│   └── services/
│       └── graph_service.py        # Graph processing logic
└── .gitignore
```

## Prerequisites

- Python 3.8+
- pip or poetry (for dependency management)

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python main.py
```

## API Endpoints

### Pipelines
- `GET /pipelines` - Retrieve all pipelines
- `POST /pipelines` - Create a new pipeline
- `GET /pipelines/{id}` - Get pipeline details
- `PUT /pipelines/{id}` - Update pipeline
- `DELETE /pipelines/{id}` - Delete pipeline

## Configuration

Configure application settings through environment variables:
- `DEBUG` - Enable debug mode (default: False)
- `HOST` - Server host (default: 0.0.0.0)
- `PORT` - Server port (default: 8000)

## Testing

Run tests with:
```bash
pytest
```

## Contributing

Contributions are welcome. Please ensure code follows project conventions and includes tests.

## License

MIT License
