> **Note:** This README was generated using Claude (Anthropic) and reviewed by the repository owner.

# Daily News Digest

A small pipeline that fetches the day's news on topics you choose, filters and de-duplicates it, and publishes a clean digest page to GitHub Pages every day. Optionally, it can also write an AI summary of the day's news with Claude and email it to you.

Everything runs for free on GitHub Actions. You don't need a server, and you don't need to keep your computer on.

## What it does

Each day, the pipeline:

1. Fetches articles for each of your topics from [GNews](https://gnews.io/).
2. Filters out duplicates and articles that don't match your topics.
3. Saves a Markdown copy of the digest in `data/`.
4. *(Optional)* Writes a spoken-style summary of the day's news using Claude.
5. Builds an HTML page in `site/` and publishes it to GitHub Pages.
6. *(Optional)* Emails you the summary with a link to the full page.

## What you'll need

| Item | Required? | Where to get it |
|---|---|---|
| A GitHub account | Yes | [github.com](https://github.com) |
| GNews API key | Yes | Sign up at [gnews.io](https://gnews.io/). There's a free tier. |
| Claude API key | Optional, for the summary | [console.anthropic.com](https://console.anthropic.com). Pay-per-use. |
| Gmail address + app password | Optional, for the email | See [Setting up a Gmail app password](#setting-up-a-gmail-app-password) below |

**Optional features:** to skip the summary, leave the Claude key blank. To skip the email, leave the Gmail password blank. The rest of the pipeline runs normally either way. If the Claude key is missing, the summary is replaced with a short note saying so.

## Setup on GitHub

These steps get the digest running automatically every day.

### 1. Make your own copy

Click **Use this template** at the top of this repository and create a new repository under your account. Forking also works.

### 2. Choose your topics and name

Open `src/config.py` and edit:

- `TOPICS`: the subjects you want news on. Each one becomes a search, so short phrases work best, such as `"renewable energy"` or `"space exploration"`.
- `ARTICLES_PER_TOPIC`: how many articles to request per topic.
- `USER_NAME`: the name that appears in the email subject line ("Daily News for ___").

Commit your changes.

### 3. Add your keys as repository secrets

Your keys must never be committed to the repository. Instead, store them as GitHub secrets:

1. In your repository, go to **Settings → Secrets and variables → Actions**.
2. Click **New repository secret** and add each of these, using the names exactly as written:

| Secret name | Value |
|---|---|
| `GNEWS_API_KEY` | Your GNews API key |
| `CLAUDE_API` | Your Claude API key *(optional)* |
| `GMAIL_ADDRESS` | Your Gmail address *(optional)* |
| `GMAIL_APP_PASSWORD` | Your Gmail app password *(optional)* |

For an optional feature you don't want, just don't add its secret.

### 4. Turn on GitHub Actions

On a copied repository, GitHub may disable workflows until you allow them. Open the **Actions** tab and, if prompted, click the button to enable workflows.

### 5. Run it once by hand

1. Go to the **Actions** tab and click **Daily Digest** in the left sidebar.
2. Click **Run workflow**, keep the branch as `main`, and confirm.
3. Wait for the green check mark (about a minute).

This first run creates a branch called `gh-pages` that holds your published page. The next step needs that branch to exist, which is why you run the workflow first.

### 6. Turn on GitHub Pages

1. Go to **Settings → Pages**.
2. Under **Build and deployment**, set the source to **Deploy from a branch**.
3. Choose the `gh-pages` branch and the `/ (root)` folder, then save.

After a minute or two, your digest will be live at:

```
https://<your-github-username>.github.io/<your-repo-name>/
```

That's it. From now on, the digest updates every day on its own.

## Things to know

- **Your digest page is public.** Anyone with the link can see it. Your keys stay private, but the list of headlines and the summary do not.
- **The schedule is in UTC.** The workflow runs daily at 12:00 UTC. To change the time, edit the `cron` line in `.github/workflows/daily-digest.yml`. A tool like [crontab.guru](https://crontab.guru) can help you write the schedule.
- **Scheduled runs can be late or paused.** GitHub sometimes delays scheduled runs when it's busy. It also pauses schedules on public repositories that have had no activity for 60 days. If your digest stops updating, check the **Actions** tab for a banner offering to re-enable the workflow.
- **The email goes to yourself.** It's sent from your Gmail address to the same address.
- **API limits and costs.** Each run makes one GNews request per topic, so check that your GNews plan's daily limit covers your number of topics. Claude usage is billed per request, and one summary a day is a small amount, but check current pricing on Anthropic's site.

## Setting up a Gmail app password

Gmail won't let scripts sign in with your normal password. Instead, you create a separate "app password" just for this project:

1. Turn on **2-Step Verification** for your Google account if it isn't already on. App passwords require it.
2. Go to your Google Account settings and search for **App passwords**.
3. Create a new app password (name it something like "news digest").
4. Copy the 16-character password Google gives you. That's your `GMAIL_APP_PASSWORD`.

You can delete the app password at any time to cut off access.

## Running it on your own computer

This is useful for testing changes before pushing them.

1. Clone your repository and open a terminal in its top folder.
2. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Make a copy of `.env.example`, name it `.env`, and fill in your keys. Leave optional ones blank if you don't want those features. `.env` is already in `.gitignore`, so it won't be committed.
4. Run the pipeline:
   ```
   python src/run.py
   ```
   The output goes to the `data/` and `site/` folders at the top of the project, no matter which folder you run the command from. Open `site/index.html` in a browser to see the page.
5. *(Optional)* Send the email, passing the link you want included:
   ```
   python src/send_email.py https://<your-github-username>.github.io/<your-repo-name>/
   ```

## Running the tests

```
pytest -v
```

The tests also run automatically on GitHub whenever you push to `main` or open a pull request into it.

## Project structure

```
.github/workflows/
  daily-digest.yml   - runs the pipeline daily, publishes the page, sends the email
  ci.yaml            - runs the tests on pushes and pull requests
src/
  config.py          - your settings: topics, articles per topic, name, file paths
  fetch_news.py      - fetches articles from GNews
  filter_news.py     - removes duplicates and off-topic articles
  digest.py          - formats the digest as Markdown and HTML and saves it
  llm_summary.py     - writes the optional Claude summary
  send_email.py      - sends the optional email
  run.py             - runs the whole pipeline in order
tests/
  test_filter_news.py - tests for the filtering logic
.env.example         - template for your local .env file
```

The `data/` and `site/` folders are created when the pipeline runs and are not committed to the repository.


## License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for more information.
