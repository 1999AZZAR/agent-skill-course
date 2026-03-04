# API Endpoints Reference

## Base URL
`https://jsonplaceholder.typicode.com`

## Endpoints

### Posts
| Method | Path | Description |
| :--- | :--- | :--- |
| GET | `/posts` | List all posts |
| GET | `/posts/{id}` | Get single post |
| GET | `/posts?_limit=N` | Limit results |

### Response Format
```json
{
  "userId": 1,
  "id": 1,
  "title": "Post title",
  "body": "Post content..."
}
```

### Error Handling
- `404`: Resource not found
- `500`: Server error
- Timeout: 10 seconds default
