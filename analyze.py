import os
import requests
import praw
import pandas as pd
from datetime import datetime
from transformers import pipeline
import matplotlib.pyplot as plt
from collections import Counter

# =======================
# CONFIG
# =======================
SUBREDDIT = "politics"
DATE = "2026-01-27"
TOP_POSTS = 10
TOP_COMMENTS = 10

# =======================
# REDDIT AUTH (PRAW CONFIG)
# =======================
reddit = praw.Reddit(
    config_interpolation="basic"
)

# =======================
# EMOTION MODEL (GoEmotions)
# =======================
print("Loading GoEmotions RoBERTa model...")

classifier = pipeline(
    task="text-classification",
    model="SamLowe/roberta-base-go_emotions",
    top_k=None
)

# =======================
# FETCH POSTS
# =======================
print("Fetching posts...")

date_obj = datetime.strptime(DATE, "%Y-%m-%d")
start_ts = int(date_obj.replace(hour=0, minute=0).timestamp())
end_ts = int(date_obj.replace(hour=23, minute=59).timestamp())

# Fetch posts from subreddit using PRAW (Pushshift API is no longer available)
print(f"Fetching top posts from r/{SUBREDDIT}...")
subreddit = reddit.subreddit(SUBREDDIT)
posts = []

# Get top posts from the specified timeframe. Try several time filters to increase chance of finding posts.
for tf in ("day", "week", "month", "year", "all"):
    for post in subreddit.top(time_filter=tf, limit=500):
        post_ts = int(post.created_utc)
        if start_ts <= post_ts <= end_ts:
            posts.append({
                "id": post.id,
                "title": post.title,
                "score": post.score,
                "selftext": post.selftext,
                "created_utc": post_ts
            })
    if posts:
        print(f"Found posts using time_filter='{tf}'")
        break

print(f"Found {len(posts)} posts")

if not posts:
    print("No posts found using subreddit.top(time_filter='month'). Falling back to subreddit.new()...")
    for post in subreddit.new(limit=1000):
        post_ts = int(post.created_utc)
        if start_ts <= post_ts <= end_ts:
            posts.append({
                "id": post.id,
                "title": post.title,
                "score": post.score,
                "selftext": post.selftext,
                "created_utc": post_ts
            })

    print(f"Found {len(posts)} posts after fallback")

posts_sorted = sorted(posts, key=lambda x: x.get("score", 0), reverse=True)[:TOP_POSTS]

# =======================
# PROCESS POSTS + COMMENTS
# =======================
rows = []
emotion_sum = Counter()

print("Processing posts and comments...")

for p in posts_sorted:
    post = reddit.submission(id=p["id"])

    post.comments.replace_more(limit=0)
    comments = post.comments[:TOP_COMMENTS]

    objects = [post] + comments

    for obj in objects:
        if hasattr(obj, "selftext"):
            text = f"{obj.title} {obj.selftext}"
            obj_type = "Post"
        else:
            text = obj.body
            obj_type = "Comment"

        text = text.strip()
        if not text:
            continue

        text_for_model = text[:512]

        try:
            outputs = classifier(text_for_model)[0]
        except Exception as e:
            print("Model error:", e)
            continue

        # sum emotions
        for emo in outputs:
            emotion_sum[emo["label"]] += float(emo["score"])

        # take top emotion for row
        top_emo = max(outputs, key=lambda x: x["score"])

        rows.append({
            "Type": obj_type,
            "PostID": post.id,
            "Author": str(obj.author),
            "Score": obj.score,
            "TopEmotion": top_emo["label"],
            "TopEmotionScore": round(float(top_emo["score"]), 4),
            "Text": text[:300].replace("\n", " ")
        })

# =======================
# DATAFRAME
# =======================
df = pd.DataFrame(rows)
print(f"Collected {len(df)} rows")

# =======================
# EMOTION PLOT
# =======================
print("Generating emotion plot...")

os.makedirs("docs", exist_ok=True)
if not emotion_sum:
    print("No emotions collected — skipping plot generation.")
    labels = []
    scores = []
else:
    labels, scores = zip(*emotion_sum.most_common())
    labels = labels[:28]
    scores = scores[:28]

    color_map = {
    'admiration': '#2E8B57',
    'amusement': '#FFD700',
    'anger': '#D62728',
    'annoyance': '#FF4500',
    'approval': '#228B22',
    'caring': '#FF69B4',
    'confusion': '#7F7F7F',
    'curiosity': '#1E90FF',
    'desire': '#8B0000',
    'disappointment': '#708090',
    'disapproval': '#A0522D',
    'disgust': '#8B4513',
    'embarrassment': '#FF7F50',
    'excitement': '#FF1493',
    'fear': '#6A5ACD',
    'gratitude': '#DAA520',
    'grief': '#483D8B',
    'joy': '#FFD54F',
    'love': '#FF69B4',
    'nervousness': '#8A2BE2',
    'optimism': '#32CD32',
    'pride': '#000080',
    'realization': '#808000',
    'relief': '#66CDAA',
    'remorse': '#800000',
    'sadness': '#1F77B4',
    'surprise': '#FF8C00',
    'neutral': '#A9A9A9'
}

default_color = '#808080'
colors = [color_map.get(lbl.lower(), default_color) for lbl in labels]

plt.figure(figsize=(10, 8))
y_pos = range(len(labels))
plt.barh(y_pos, scores, color=colors)
plt.yticks(y_pos, labels)
plt.gca().invert_yaxis()
plt.xlabel("Score (summed)")
plt.title("GoEmotions – Emotion distribution")
plt.tight_layout()
plt.savefig("docs/emotions.png")
plt.close()

# If no emotions were collected, don't attempt to reference the image in HTML
img_html = '<img src="emotions.png">'
if not emotion_sum:
    img_html = '<p>No emotion plot generated (no data).</p>'

# =======================
# HTML GENERATION
# =======================
print("Generating HTML...")

table_html = df.to_html(index=False, escape=False)

html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Reddit Emotion Analysis</title>
<style>
body {{
    font-family: Arial, sans-serif;
    margin: 40px;
}}
table {{
    border-collapse: collapse;
    width: 100%;
    font-size: 12px;
}}
th, td {{
    border: 1px solid #ccc;
    padding: 6px;
    vertical-align: top;
}}
th {{
    background-color: #f0f0f0;
}}
</style>
</head>
<body>

<h1>Reddit Emotion Analysis (GoEmotions / RoBERTa)</h1>

<p><b>Subreddit:</b> {SUBREDDIT}</p>
<p><b>Date:</b> {DATE}</p>
<p><b>Rows:</b> {len(df)}</p>

<h2>Emotion distribution</h2>
{img_html}

<h2>Details (top emotion per text)</h2>

{table_html}

</body>
</html>
"""

with open("docs/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("DONE.")
print("Open: docs/index.html")
