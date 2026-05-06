import os
from datetime import datetime, timezone

from flask import Flask, jsonify, request, send_from_directory

from firebase_config import get_firestore_client

BASE_DIR = os.path.dirname(__file__)
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, '..', 'frontend'))

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path='')

firestore_client = get_firestore_client()


@app.route('/')
def index():
    return send_from_directory(FRONTEND_DIR, 'index.html')


@app.route('/<path:path>')
def static_files(path):
    target = os.path.join(FRONTEND_DIR, path)
    if os.path.exists(target):
        return send_from_directory(FRONTEND_DIR, path)
    return send_from_directory(FRONTEND_DIR, 'index.html')


@app.route('/api/moods', methods=['GET'])
def list_moods():
    docs = firestore_client.collection('mood_entries').order_by('created_at', direction='DESCENDING').stream()
    results = [dict(id=doc.id, **doc.to_dict()) for doc in docs]
    return jsonify(results)


@app.route('/api/moods', methods=['POST'])
def create_mood():
    payload = request.get_json() or {}
    mood = payload.get('mood')
    user_id = payload.get('user_id', 'anonymous')
    notes = payload.get('notes', '')

    if not mood:
        return jsonify({'error': 'Field "mood" is required.'}), 400

    doc_ref = firestore_client.collection('mood_entries').document()
    doc_ref.set({
        'user_id': user_id,
        'mood': mood,
        'notes': notes,
        'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
    })

    return jsonify({'id': doc_ref.id, 'message': 'Mood saved successfully.'}), 201


@app.route('/api/journals', methods=['GET'])
def list_journals():
    docs = firestore_client.collection('journal_entries').order_by('created_at', direction='DESCENDING').stream()
    results = [dict(id=doc.id, **doc.to_dict()) for doc in docs]
    return jsonify(results)


@app.route('/api/journals', methods=['POST'])
def create_journal():
    payload = request.get_json() or {}
    user_id = payload.get('user_id', 'anonymous')
    title = payload.get('title', 'Untitled')
    content = payload.get('content', '')

    if not content:
        return jsonify({'error': 'Field "content" is required.'}), 400

    doc_ref = firestore_client.collection('journal_entries').document()
    doc_ref.set({
        'user_id': user_id,
        'title': title,
        'content': content,
        'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
    })

    return jsonify({'id': doc_ref.id, 'message': 'Journal entry created successfully.'}), 201


@app.route('/api/users/<user_id>', methods=['GET'])
def get_user_profile(user_id):
    doc = firestore_client.collection('users').document(user_id).get()
    if not doc.exists:
        return jsonify({'error': 'User not found.'}), 404
    return jsonify({'id': doc.id, **doc.to_dict()})


@app.route('/api/users/<user_id>', methods=['POST'])
def create_user_profile(user_id):
    payload = request.get_json() or {}
    name = payload.get('name', '')
    email = payload.get('email', '')

    if not email:
        return jsonify({'error': 'Field "email" is required.'}), 400

    doc_ref = firestore_client.collection('users').document(user_id)
    doc_ref.set({
        'name': name,
        'email': email,
        'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
    })
    return jsonify({'id': user_id, 'message': 'User profile created.'}), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
