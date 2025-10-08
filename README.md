# Recipe & Post API

A Flask-based API that provides recipe generation using Google's Gemini AI and post management functionality.

## Features

- **Recipe Generation**: Generate recipes from ingredients using Gemini AI
- **Post Management**: Create, like, and comment on posts
- **RESTful API**: Clean, organized API endpoints
- **CORS Support**: Cross-origin resource sharing enabled
- **Error Handling**: Comprehensive error handling and validation

## Project Structure

```
├── app/
│   ├── __init__.py
│   ├── main.py              # Flask app factory
│   ├── config.py            # Configuration settings
│   ├── api/
│   │   ├── __init__.py
│   │   ├── recipe_routes.py # Recipe API endpoints
│   │   └── post_routes.py   # Post API endpoints
│   ├── models/
│   │   ├── __init__.py
│   │   ├── recipe.py        # Recipe data models
│   │   └── post.py          # Post data models & database
│   └── services/
│       ├── __init__.py
│       └── gemini_service.py # Gemini AI integration
├── main.py                  # Application entry point
├── requirements.txt
├── Procfile                 # Heroku deployment
└── README.md
```

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables**:
   ```bash
   # Windows PowerShell
   $env:GEMINI_API_KEY="your_gemini_api_key_here"
   
   # Windows CMD
   set GEMINI_API_KEY=your_gemini_api_key_here
   
   # Linux/Mac
   export GEMINI_API_KEY="your_gemini_api_key_here"
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

## API Endpoints

### Health Check
- `GET /health` - Check if API is running

### Recipe Generation
- `POST /api/recipe/generate` - Generate recipe from ingredients
  ```json
  {
    "ingredients": ["chicken", "rice", "vegetables"]
  }
  ```

### Post Management
- `GET /api/posts/` - Get all posts
- `POST /api/posts/` - Create a new post
  ```json
  {
    "id": 1,
    "title": "My Post",
    "content": "Post content here"
  }
  ```
- `POST /api/posts/{id}/like` - Like a post
- `POST /api/posts/{id}/comment` - Add comment to post
  ```json
  {
    "comment": "Great post!"
  }
  ```

## Environment Variables

- `GEMINI_API_KEY` - Required: Your Google Gemini API key
- `FLASK_ENV` - Optional: Set to 'production' for production mode
- `DEBUG` - Optional: Set to 'true' for debug mode
- `HOST` - Optional: Host to bind to (default: 0.0.0.0)
- `PORT` - Optional: Port to bind to (default: 5000)

## Deployment

The app is ready for deployment on platforms like Heroku, Railway, or any platform that supports Python web apps.

For Heroku:
1. Create a new Heroku app
2. Set the `GEMINI_API_KEY` environment variable
3. Deploy using Git or GitHub integration

## Development

The project follows Flask best practices:
- **Blueprint-based routing** for organized API endpoints
- **Service layer** for business logic separation
- **Model layer** for data structures and validation
- **Configuration management** for different environments
- **Error handling** with proper HTTP status codes