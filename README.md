> **Note:** This README was generated using Claude (Anthropic).

# Daily News Digest

Fetches the day's news on topics you choose, filters out duplicates, and publishes a digest page to GitHub Pages every day. Optionally, it writes an AI summary with Claude and emails it to you. It runs for free on GitHub Actions, with no server needed. (GITHUB sometimes skips run for some reason, so if you don't see an email some days, or it's not at the scheduled time, don't be alarmed).

## Setup

1. **Copy the repo.** Click **Use this template** and create your own repository.
2. **Pick your topics.** In `src/config.py`, edit `TOPICS`, `ARTICLES_PER_TOPIC`, and `USER_NAME` (used in the email subject).
3. **Add your keys** under **Settings → Secrets and variables → Actions → New repository secret**:
   - `GNEWS_API_KEY`: required. Get a free key at [gnews.io](https://gnews.io/).
   - `CLAUDE_API`: optional, for the summary. Get one at [console.anthropic.com](https://console.anthropic.com).
   - `GMAIL_ADDRESS` and `GMAIL_APP_PASSWORD`: optional, for the email. You need a [Gmail app password](https://support.google.com/accounts/answer/185833), not your normal password.

   To skip the summary or email, just don't add those keys.
4. **Run it once.** In the **Actions** tab, enable workflows if asked, then open **Daily Digest → Run workflow**.
5. **Turn on Pages.** Under **Settings → Pages**, deploy from the `gh-pages` branch, `/ (root)` folder. That branch is created by the first run, which is why step 4 comes first.

Your digest will be live at `https://<your-username>.github.io/<your-repo-name>/` and will update daily.

## Good to know

- The digest page is **public**. Your keys stay private.
- It runs daily at **12:00 UTC**. Change the `cron` line in `.github/workflows/daily-digest.yml` to adjust.
- GitHub pauses schedules on repos with no activity for 60 days. If updates stop, check the Actions tab for a re-enable button.
- Each run makes one GNews request per topic, so check your plan's daily limit. Claude usage is billed per request.

## Running locally

```
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your keys, then:

```
python src/run.py
```

Output goes to `data/` and `site/` in the project folder. Run the tests with `pytest -v`.

## License

MIT. See [`LICENSE`](LICENSE).
