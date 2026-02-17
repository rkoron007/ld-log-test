# LaunchDarkly Log Test

Super simple app to test LaunchDarkly syslog log drain with Render.

## Setup (4 steps)

### 1. Set Up LaunchDarkly

**Get your Client-side ID:**
1. Go to https://app.launchdarkly.com
2. Log in (or create account if needed)
3. **Get your Client-side ID:**
   - Click project dropdown (top left) 
   - Select **Project settings**
   - Click **Environments** tab
   - Copy the **Client-side ID** (looks like: `62axxxxxxxxxxxxx`)
   - Save this - you'll need it in step 3!

**About Observability:**
- Observability may already be enabled by default
- You can check by looking for **Observe** in the left sidebar
- If you don't see it, you might need to request access from your account admin
- The logs feature works as long as you have a valid Client-side ID!

### 2. Deploy to Render
- Render Dashboard → https://dashboard.render.com
- Click **New** → **Blueprint**
- Connect to `rkoron007/ld-log-test` repo
- Click **Apply** to deploy

### 3. Configure Log Stream in Render

**This is the key step that connects Render to LaunchDarkly:**

1. In Render, click your **account dropdown** (top right corner)
2. Select **Account Settings**
3. Click **Log Streams** tab on the left
4. Click **Add Log Stream** button
5. Fill in:
   - **Endpoint**: `syslog.observability.app.launchdarkly.com:34302`
   - **Token**: Paste your LaunchDarkly Client-side ID from step 1
6. Click **Save**

Now all logs from your Render services will stream to LaunchDarkly! 🎉

### 4. Test It!

Once deployed, generate some logs:

```bash
# Replace with your actual Render app URL
curl https://ld-log-test.onrender.com/test
curl https://ld-log-test.onrender.com/test?msg=Hello+LaunchDarkly
curl https://ld-log-test.onrender.com/spam
```

**View logs in LaunchDarkly:**
1. Go to https://app.launchdarkly.com
2. Click **Observe** in the left sidebar
3. Click **Logs**
4. You should see your logs! 🎉

*Note: Logs may take 1-2 minutes to appear initially*

## Endpoints

- `/` - Homepage
- `/test` - Generate a test log (add `?msg=your+message`)
- `/spam` - Generate 10 logs quickly

## Troubleshooting

**No logs appearing?**
- ✅ Verify Observability is enabled in LaunchDarkly Billing
- ✅ Check Client-side ID is correct in Render Log Stream
- ✅ Wait 2-3 minutes for initial setup
- ✅ Make sure app is deployed and running in Render

**Where to check:**
- LaunchDarkly: https://app.launchdarkly.com → Observe → Logs
- Render logs: Dashboard → Your service → Logs tab

That's it! 🚀
