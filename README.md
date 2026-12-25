# Muse Gym Tracker

A simple, password-gated strength dashboard and workout logger hosted on GitHub Pages.
It reads and updates `exercise.csv` in this repository.

## What it shows

- **Overall summary first:** one composite score blending muscle-group strength with consistency.
- **Am I progressing?** Median exercise change over the last 8 weeks versus the previous 8 weeks.
- **3×10-equivalent weight:** every weighted set is normalised to the estimated weight for 3 sets of 10 reps.
  - Estimated 1RM = `weight × (1 + reps / 30)` (Epley)
  - 3×10-equivalent = `weight × (30 + reps) / 40`, with reps capped at 20 for the estimate
  - Session score = average of the best 3 sets
- **Muscle index:** 100 = early baseline. Recent exercises count more; stale exercises fade with a ~45-day half-life, so switching exercises does not instantly hide a decline, but an abandoned exercise eventually stops affecting the score.
- **Consistency:** sessions/week, active streak, and a scrollable calendar heatmap (darker = more sets).
- **Chips, not dropdowns:** time range and muscle group are selectable chips.
- **Exercise trends:** every exercise is listed with a sparkline; expand it for the full chart and recent sessions.
- **Log tab:** pick a date, edit existing sets, describe a workout in plain text, or tick exercises manually by category.
- **About you:** age, sex, bodyweight, height, training years, goal, days/week and session length, saved in `gym-data.json`.
- **Strength percentile by muscle:** radar + percentile bars versus regular lifters of similar age/bodyweight. Every exercise in a category contributes; recent exercises are weighted more (60-day half-life), with allometric bodyweight scaling and age-graded standards.
- **Average sets/week:** colour-coded KPI and 12-week bar chart (red <36, amber 36–59, green 60–83, bright 84+), plus sets/week on each muscle card.
- **AI review & 7-day plan:** optional Claude Haiku 5.5 review, only when you tap the button. It returns a structured verdict, category-by-category percentile assessment, next-4-weeks actions and a 7-day plan with exercises, sets, reps and weights. The review, date, usage and stats snapshot are appended to `gym-data.json`, displayed until the next review, and trended over time — so it is visible on every device.
- **Copy prompt:** copy the exact AI review or workout prompt and paste it into free Claude chat instead of using the API.
- **Recommended workout:** in the Log tab, get a free local Smart pick or an AI recommendation for 4 days/week, 45–60 minutes, about 8 exercises × 3 sets × 10 reps with weights, then add it to the selected day in one tap.

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole app (dashboard + logger + setup) |
| `exercise.csv` | Your workout data — the single source of truth |
| `gym-data.json` | About-you profile, AI review history with dates/stats, and the latest recommended workout |
| `.github/workflows/pages.yml` | Validates the CSV and deploys GitHub Pages on every push |
| `scripts/validate_csv.py` | CSV sanity check used by the workflow |

CSV columns (do not rename them):

```text
exercise,date,category,weight lbs,reps,distance_meter,incline,time_seconds
```

Dates are `DD-MM-YYYY`. Bodyweight sets use weight `0`. Assisted pull-ups use negative weight (assistance).

---

## Setup, step by step (noob-friendly)

### 1. Turn on GitHub Pages

1. Open this repository on GitHub.
2. Click **Settings** (top of the repo).
3. In the left sidebar, click **Pages**.
4. Under **Build and deployment → Source**, choose **GitHub Actions**.
5. Go to the **Actions** tab. If asked, click **I understand my workflows, enable them**.
6. Open the latest **Deploy gym tracker** run. When it is green, your site is live at:

   `https://ankitrana90.github.io/muse-gym-tracker/`

Every time `exercise.csv` or `index.html` changes on `main`, the workflow validates the CSV and redeploys automatically. Give it a minute after saving a workout.

### 2. Create a GitHub token so the page can save workouts

The page needs permission to commit `exercise.csv` and `gym-data.json`. Use a token that can touch **only this repo**:

1. On GitHub, click your profile photo → **Settings**.
2. Left sidebar, bottom: **Developer settings**.
3. **Personal access tokens → Fine-grained tokens → Generate new token**.
4. Name it `gym-tracker`, set an expiry you are comfortable with (e.g. 1 year).
5. **Repository access:** choose **Only select repositories** → select **muse-gym-tracker**.
6. **Permissions → Repository permissions → Contents:** set to **Read and write**. Leave everything else as no access.
7. Click **Generate token** and copy it immediately (you will not see it again).
8. Open your tracker site, create your password, and paste the token when asked — or later in the **Setup** tab. Tap **Save encrypted setup**, then **Test GitHub access**.

The token is encrypted in your browser with your password (AES-GCM). It is never committed to GitHub.
On a new phone/browser, open the site, create the same password, and paste the token again in Setup.

### 3. Optional: Claude AI review for pennies

1. Go to the Anthropic Console (`console.anthropic.com`), create an API key, and add a small credit (e.g. $5). Set a low monthly spend limit if you like.
2. In the tracker, open **Setup**, paste the key, and **Save encrypted setup**.
3. On the Progress tab, tap **Review with Claude** whenever you want a review. Nothing is sent until you tap.

Cost maths: the app uses Claude Haiku 5.5 (`claude-haiku-5-5`), the cheapest Claude model, listed at $0.10 per million input tokens and $0.50 per million output tokens for prompts under 100K tokens. A full review is roughly 5,000 input + up to 1,600 output tokens, about **$0.0013 per review** — weekly reviews cost roughly **7 cents a year**, so $1 should last well over a decade. Prices can change; the app shows actual usage and cost after each review. Note: Haiku 5.5 rejects `temperature`/`top_p`/`top_k`, so the app does not send them.

### 4. Daily use

1. Open the site and enter your password.
2. **Progress** tab: overall verdict, muscle cards, consistency calendar, exercise trends.
3. **Log workout** tab: pick the date.
   - **Describe it:** paste text like:

     ```text
     Cable Face Pull
     Set 1: 10 reps x 35 lbs
     Set 2: 10 reps x 35 lbs
     Set 3: 10 reps x 35 lbs

     Bicycle Crunch
     Set 1: 30 reps x BW
     ```

     Tap **Detect exercises**, check the preview, then **Add detected exercises to day**.
   - **Add manually:** tap a category chip, tick the exercises you performed (3 sets are pre-filled from last time), expand/edit sets in the day list.
4. Tap **Save day to GitHub**. This commits the updated `exercise.csv`; Pages redeploys in about a minute.
5. Editing an old day works the same way: pick that date, change sets, save. Only that date is replaced.

## Privacy — please read

- If this repository is **public**, `exercise.csv`, `gym-data.json` (including About-you details and AI reviews) and the Pages site are readable by anyone with the link. The password stops casual opening of the page and protects your saved token/API key on your device, but it cannot make a public CSV private.
- If you want the data private, make the repository private and use a host with access control, or accept that GitHub Pages sites are generally public.
- Never paste your GitHub token or Claude key into the repository, an issue, or a chat. If one leaks, revoke it immediately in GitHub/Anthropic settings and create a new one.
- Forgot the page password? Use **Reset this device** on the lock screen. That only deletes the encrypted setup in that browser; your GitHub data is untouched. You will need to paste the token/key again.

## Troubleshooting

- **“Could not load exercise.csv”** — wait for the Actions deploy to finish, check **Settings → Pages → Source = GitHub Actions**, and hard-refresh.
- **Save failed: Bad credentials / 401** — token expired or mistyped. Create a new fine-grained token and paste it in Setup.
- **Save failed: 403 / Resource not accessible** — token lacks **Contents: Read and write** or does not include this repository.
- **Save failed: sha / conflict** — the CSV changed elsewhere. Tap **Reload CSV**, re-check the day, save again.
- **AI review failed** — check the Claude key, credit balance, and spend limit in the Anthropic Console.
- **Workflow red in Actions** — open the run; the validator prints the exact CSV row that is malformed.
