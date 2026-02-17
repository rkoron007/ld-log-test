# LaunchDarkly Log Test

Super simple app to test LaunchDarkly syslog log drain with Render.

## Setup (3 steps)

### 1. Deploy to Render
- Push this folder to GitHub
- Render Dashboard → New → Blueprint
- Connect repo → Deploy

### 2. Configure Log Stream
- Render → Account Settings → Log Streams
- Add Log Stream:
  - Endpoint: `syslog.observability.app.launchdarkly.com:34302`
  - Token: Your LaunchDarkly Client-side ID

### 3. Test
```bash
# Generate logs
curl https://your-app.onrender.com/test
curl https://your-app.onrender.com/spam

# Check LaunchDarkly → Observe → Logs
```

That's it! 🎉
