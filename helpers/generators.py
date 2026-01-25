import uuid


def generate_user_data():
    email = f'test_user{str(uuid.uuid4())[:8]}@example.com'
    password = f'password{str(uuid.uuid4())[:4]}'
    name = 'Test-Name'
    return {
        "email": email,
        "password": password,
        "name": name,
    }