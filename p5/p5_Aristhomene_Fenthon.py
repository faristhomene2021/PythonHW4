#Fenthon Aristhomene
#z23597968
#Question 5


"""A simple Flask comment board."""

import csv
import os
from datetime import datetime

from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = b'p5-comment-board-secret'

comments_file_name = os.path.join(os.path.dirname(__file__), "comments.csv")
comment_page_template = "index.html"


def load_comments():
    """Load all comments from the CSV file."""
    if not os.path.exists(comments_file_name):
        return []

    with open(comments_file_name, "r", newline="", encoding="utf-8") as fileobj:
        reader = csv.DictReader(fileobj)
        return list(reader)


def save_comment(author, comment, hashtags):
    """Append one comment and its details to the CSV file."""
    file_exists = os.path.exists(comments_file_name)
    hashtag_list = [word for word in hashtags.replace(",", " ").split() if word.startswith("#")]
    for word in comment.replace(",", " ").split():
        if word.startswith("#"):
            hashtag = word
            if hashtag not in hashtag_list:
                hashtag_list.append(hashtag)

    with open(comments_file_name, "a", newline="", encoding="utf-8") as fileobj:
        writer = csv.writer(fileobj)
        if not file_exists:
            writer.writerow(["author", "date", "time", "comment", "hashtags"])
        now = datetime.now()
        writer.writerow([
            author,
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            comment,
            ", ".join(hashtag_list),
        ])


@app.route("/", methods=["GET", "POST"])
def show_comments():
    """Save submitted comments and display the comment board."""
    if request.method == "POST":
        author = request.form.get("author", "").strip()
        comment = request.form.get("comment", "").strip()
        hashtags = request.form.get("hashtags", "").strip()
        if author:
            session["author"] = author
        else:
            author = session.get("author", "")

        if author and comment:
            save_comment(author, comment, hashtags)

    author = session.get("author", "")
    comments = load_comments()
    return render_template(comment_page_template, author=author, comments=comments)


@app.route("/search", methods=["GET"])
def search_comments():
    """Find comments matching the optional author and all search terms."""
    author_search = request.args.get("author", "").strip()
    terms_search = request.args.get("terms", "").strip()
    search_terms = terms_search.split()

    matching_comments = []
    for comment in load_comments():
        if author_search and author_search.casefold() not in comment["author"].casefold():
            continue

        searchable_text = (comment["comment"] + " " + comment["hashtags"]).casefold()
        if all(term.casefold() in searchable_text for term in search_terms):
            matching_comments.append(comment)

    return render_template(
        "search.html",
        comments=matching_comments,
        author_search=author_search,
        terms_search=terms_search,
        search_description="; ".join(value for value in (author_search, terms_search) if value)
        or "all comments",
    )


if __name__ == "__main__":
    # macOS may use port 5000 for AirPlay Receiver.
    app.run(debug=True, port=5001)
