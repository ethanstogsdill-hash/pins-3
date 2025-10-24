# Pinterest API v5 Reference

This document provides a quick reference for the Pinterest API v5 endpoints used in this dashboard.

## Base URL

```
https://api.pinterest.com/v5
```

## Authentication

All requests require Bearer token authentication:

```
Authorization: Bearer {access_token}
```

## Rate Limits

- **Default**: 200 requests per minute per user
- **Per endpoint**: May vary
- **Headers**: Check `X-RateLimit-Remaining` and `X-RateLimit-Reset`

## Endpoints Used

### User Account

#### Get User Account
```http
GET /user_account
```

**Response:**
```json
{
  "username": "string",
  "account_type": "BUSINESS",
  "profile_image": "url",
  "website_url": "url",
  "follower_count": 10000,
  "following_count": 500,
  "board_count": 25,
  "pin_count": 1000
}
```

#### Get User Analytics
```http
GET /user_account/analytics?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&metric_types=IMPRESSION,SAVE
```

**Parameters:**
- `start_date` (required): Start date in YYYY-MM-DD format
- `end_date` (required): End date in YYYY-MM-DD format
- `metric_types` (required): Comma-separated list of metrics
- `split_field` (optional): How to split data (NO_SPLIT, OWNED_CONTENT)

**Metric Types:**
- `IMPRESSION`
- `SAVE`
- `PIN_CLICK`
- `OUTBOUND_CLICK`
- `ENGAGEMENT`

**Response:**
```json
{
  "all": {
    "daily_metrics": [
      {
        "date": "2024-01-01",
        "metrics": {
          "IMPRESSION": 10000,
          "SAVE": 500
        }
      }
    ]
  }
}
```

### Boards

#### List Boards
```http
GET /boards?page_size=25&bookmark=string
```

**Parameters:**
- `page_size`: Number of results (1-100, default 25)
- `bookmark`: Pagination token

**Response:**
```json
{
  "items": [
    {
      "id": "board_id",
      "name": "Board Name",
      "description": "Description",
      "follower_count": 100,
      "pin_count": 50,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ],
  "bookmark": "next_page_token"
}
```

#### Get Board Analytics
```http
GET /boards/{board_id}/analytics?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD
```

**Response:** Similar to user analytics format

### Pins

#### List Pins
```http
GET /pins?page_size=25&bookmark=string
```

**Response:**
```json
{
  "items": [
    {
      "id": "pin_id",
      "title": "Pin Title",
      "description": "Description",
      "board_id": "board_id",
      "media": {
        "media_type": "image"
      },
      "created_at": "2024-01-01T00:00:00Z"
    }
  ],
  "bookmark": "next_page_token"
}
```

#### Get Pin Analytics
```http
GET /pins/{pin_id}/analytics?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD
```

**Metric Types:**
- `IMPRESSION`
- `SAVE`
- `PIN_CLICK`
- `OUTBOUND_CLICK`
- `VIDEO_MRC_VIEW`
- `VIDEO_AVG_WATCH_TIME`
- `VIDEO_V50_WATCH_TIME`

#### Get Top Pins
```http
GET /user_account/analytics/top_pins?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&sort_by=IMPRESSION&num_of_pins=50
```

**Parameters:**
- `sort_by`: Metric to sort by
- `num_of_pins`: Number of results (1-50)

### Search

#### Search Pins
```http
GET /search/pins?query=search+term&page_size=25
```

**Parameters:**
- `query`: Search query
- `page_size`: Results per page

**Response:**
```json
{
  "items": [
    {
      "id": "pin_id",
      "title": "Pin Title",
      "description": "Description"
    }
  ],
  "bookmark": "next_page_token"
}
```

### Audience Insights

#### Get Audience Demographics
```http
GET /user_account/analytics/audience_insights
```

**Note:** Requires business account with sufficient data.

**Response:**
```json
{
  "metrics": {
    "audience_age": [
      {
        "key": "18-24",
        "value": 25.5
      }
    ],
    "audience_gender": [
      {
        "key": "FEMALE",
        "value": 75.0
      }
    ],
    "audience_location": [
      {
        "key": "US",
        "value": 50.0
      }
    ]
  }
}
```

## Error Responses

### 400 Bad Request
```json
{
  "code": 1,
  "message": "Invalid request"
}
```

### 401 Unauthorized
```json
{
  "code": 2,
  "message": "Invalid access token"
}
```

### 403 Forbidden
```json
{
  "code": 3,
  "message": "Insufficient permissions"
}
```

### 429 Too Many Requests
```json
{
  "code": 8,
  "message": "Rate limit exceeded"
}
```

**Response Headers:**
- `X-RateLimit-Remaining`: Requests remaining
- `X-RateLimit-Reset`: Unix timestamp when limit resets
- `Retry-After`: Seconds to wait before retry

## OAuth 2.0 Flow

### 1. Authorization Request

```
https://www.pinterest.com/oauth/?
  client_id={app_id}&
  redirect_uri={redirect_uri}&
  response_type=code&
  scope=boards:read,pins:read,user_accounts:read
```

### 2. Exchange Code for Token

```http
POST /oauth/token
Authorization: Basic {base64(app_id:app_secret)}
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&
code={authorization_code}&
redirect_uri={redirect_uri}
```

**Response:**
```json
{
  "access_token": "pina_XXXXXXXX",
  "token_type": "bearer",
  "expires_in": 3600,
  "refresh_token": "XXXXXXXX",
  "scope": "boards:read,pins:read"
}
```

### 3. Refresh Token

```http
POST /oauth/token
Authorization: Basic {base64(app_id:app_secret)}

grant_type=refresh_token&
refresh_token={refresh_token}
```

## Scopes Required

This dashboard requires the following OAuth scopes:

- `boards:read` - Read board data
- `pins:read` - Read pin data
- `user_accounts:read` - Read account information
- `ads:read` - Read ads data (optional)

## Best Practices

### Rate Limiting

1. Implement exponential backoff
2. Respect `Retry-After` headers
3. Cache responses when possible
4. Batch requests where supported

### Error Handling

```python
try:
    response = client.get_pins()
except RateLimitError as e:
    wait_time = e.retry_after
    time.sleep(wait_time)
    response = client.get_pins()
except AuthenticationError:
    refresh_access_token()
    response = client.get_pins()
```

### Pagination

```python
pins = []
bookmark = None

while True:
    response = client.get_pins(bookmark=bookmark)
    pins.extend(response['items'])

    bookmark = response.get('bookmark')
    if not bookmark:
        break
```

### Date Ranges

- Maximum range: 90 days
- Format: `YYYY-MM-DD`
- Timezone: UTC
- Historical data: Up to 2 years (varies by endpoint)

## Data Freshness

- **Real-time metrics**: 15-30 minutes delay
- **Analytics data**: Updated daily
- **Demographic data**: Updated weekly
- **Trending data**: Updated hourly

## Limitations

1. **Historical Data**: Limited to 2 years for most metrics
2. **Audience Insights**: Requires business account + minimum traffic
3. **Trending API**: May require partner access
4. **Visual Search**: Requires special API access
5. **Rate Limits**: 200 requests/minute (may be lower for some endpoints)

## Dashboard Implementation

The dashboard handles these automatically:

- **Authentication**: OAuth 2.0 flow with token refresh
- **Rate Limiting**: Automatic throttling and retry logic
- **Pagination**: Automatic fetching of all pages
- **Error Handling**: Graceful degradation and error messages
- **Caching**: Data cached to reduce API calls

## Testing

Use demo mode to test without API access:

```python
# In .env
DEMO_MODE=true
```

This generates realistic sample data matching API response formats.

## Additional Resources

- [Official API Documentation](https://developers.pinterest.com/docs/api/v5/)
- [Developer Portal](https://developers.pinterest.com)
- [API Changelog](https://developers.pinterest.com/docs/api/v5/changelog/)
- [Community Forum](https://help.pinterest.com/en/business)

## Support

For API issues:
1. Check [API status page](https://status.pinterest.com/)
2. Review error messages and codes
3. Verify credentials and scopes
4. Check rate limit headers
5. Contact Pinterest support

For dashboard issues:
1. Enable demo mode to isolate API problems
2. Check terminal output for detailed errors
3. Verify environment configuration
4. Review setup guide
