from datetime import datetime, timezone

from firebase_config import get_firestore_client

firestore_client = get_firestore_client()


def seed_mood_entries():
    sample_moods = [
        {
            'user_id': 'user_1',
            'mood': 'happy',
            'notes': 'Feeling good after a walk in the park.',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
        {
            'user_id': 'user_1',
            'mood': 'sad',
            'notes': 'Missing my friends today.',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
        {
            'user_id': 'user_2',
            'mood': 'neutral',
            'notes': 'A calm and steady day.',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
    ]

    batch = firestore_client.batch()
    for item in sample_moods:
        doc_ref = firestore_client.collection('mood_entries').document()
        batch.set(doc_ref, item)
    batch.commit()
    print('Seeded mood_entries collection with sample documents.')


def seed_journal_entries():
    sample_journals = [
        {
            'user_id': 'user_1',
            'title': 'Morning Reflection',
            'content': 'Today I am grateful for the sunshine and a peaceful morning.',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
        {
            'user_id': 'user_2',
            'title': 'Evening Thoughts',
            'content': 'I finished a good book and feel relaxed.',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
    ]

    batch = firestore_client.batch()
    for item in sample_journals:
        doc_ref = firestore_client.collection('journal_entries').document()
        batch.set(doc_ref, item)
    batch.commit()
    print('Seeded journal_entries collection with sample documents.')


def seed_users():
    users = [
        {
            'id': 'user_1',
            'name': 'Alex',
            'email': 'alex@example.com',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
        {
            'id': 'user_2',
            'name': 'Taylor',
            'email': 'taylor@example.com',
            'created_at': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        },
    ]

    batch = firestore_client.batch()
    for user in users:
        doc_ref = firestore_client.collection('users').document(user['id'])
        batch.set(doc_ref, {
            'name': user['name'],
            'email': user['email'],
            'created_at': user['created_at'],
        })
    batch.commit()
    print('Seeded users collection with sample documents.')


if __name__ == '__main__':
    seed_users()
    seed_mood_entries()
    seed_journal_entries()
    print('Firestore seeding complete.')
