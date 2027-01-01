
from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_swagger_ui import get_swaggerui_blueprint

app = Flask(__name__)
SWAGGER_URL = "/api/docs"
API_URL = "/static/masterblog.json"

swagger_ui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={
        'app_name': 'Masterblog API'
    }
)

app.register_blueprint(swagger_ui_blueprint, url_prefix=SWAGGER_URL)
CORS(app)

POSTS = [
    {"id": 1, "title": "First post", "content": "This is the first post."},
    {"id": 2, "title": "Second post", "content": "This is the second post."},
]


@app.route('/api/posts', methods=['GET', 'POST'])
def handle_posts():
    if request.method == 'POST':
        data = request.get_json()

        # Check for missing fields
        if not isinstance(data, dict):
            data = {}

        missing_fields = [
            field for field in ['title', 'content']
            if field not in data
        ]

        if missing_fields:
            return jsonify({
                "error": "Missing required fields",
                "missing_fields": missing_fields
            }), 400

        # Generate a unique integer ID
        new_id = max((post['id'] for post in POSTS), default=0) + 1

        new_post = {
            "id": new_id,
            "title": data['title'],
            "content": data['content']
        }

        POSTS.append(new_post)

        return jsonify(new_post), 201

    sort = request.args.get('sort')
    direction = request.args.get('direction', 'asc')

    if sort and sort not in ['title', 'content']:
        return jsonify({"error": "Invalid sort field"}), 400

    if direction not in ['asc', 'desc']:
        return jsonify({"error": "Invalid sort direction"}), 400

    if sort:
        sorted_posts = sorted(
            POSTS,
            key=lambda post: post[sort].lower(),
            reverse=(direction == 'desc')
        )
        return jsonify(sorted_posts)

    return jsonify(POSTS)


@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    post = next(
        (post for post in POSTS if post['id'] == post_id),
        None
    )

    if post is None:
        return jsonify({"error": "Post not found"}), 404

    POSTS.remove(post)

    return jsonify({
        "message": f"Post with id {post_id} has been deleted successfully."
    }), 200

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    post = next(
        (post for post in POSTS if post['id'] == post_id),
        None
    )

    if post is None:
        return jsonify({"error": "Post not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        data = {}

    if 'title' in data:
        post['title'] = data['title']

    if 'content' in data:
        post['content'] = data['content']

    return jsonify(post), 200

@app.route('/api/posts/search', methods=['GET'])
def search_posts():
    title = request.args.get('title', '').lower()
    content = request.args.get('content', '').lower()

    results = [
        post for post in POSTS
        if (title and title in post['title'].lower())
        or (content and content in post['content'].lower())
    ]

    return jsonify(results)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5002, debug=True)
