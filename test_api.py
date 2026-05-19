import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare.settings')
import django
django.setup()
from django.test import Client

client = Client()

print('Registering user...')
response = client.post('/api/auth/register/', {
    'name': 'Test User',
    'email': 'test@example.com',
    'password': 'testpass123'
})
print('register status', response.status_code)
print(response.content.decode())

print('Logging in...')
response = client.post('/api/auth/login/', {
    'username': 'test@example.com',  # Email is used as username
    'password': 'testpass123'
}, content_type='application/json')
print('login status', response.status_code)
print(response.content.decode())

if response.status_code != 200:
    raise SystemExit('Login failed')

token = response.json().get('access')
headers = {'HTTP_AUTHORIZATION': f'Bearer {token}'}

print('Creating doctor...')
response = client.post('/api/doctors/', {
    'name': 'Dr. Who',
    'specialization': 'Time Travel',
    'phone': '1234567890'
}, content_type='application/json', **headers)
print('doctor status', response.status_code)
print(response.content.decode())

doctor_id = response.json().get('id')

print('Creating patient...')
response = client.post('/api/patients/', {
    'name': 'John Doe',
    'age': 30,
    'gender': 'M',
    'address': '123 Main St'
}, content_type='application/json', **headers)
print('patient status', response.status_code)
print(response.content.decode())
patient_id = response.json().get('id')

print('Creating mapping...')
response = client.post('/api/mappings/', {
    'patient': patient_id,
    'doctor': doctor_id
}, content_type='application/json', **headers)
print('mapping status', response.status_code)
print(response.content.decode())

print('Fetching patients...')
response = client.get('/api/patients/', **headers)
print('patients', response.status_code)
print(response.content.decode())

print('Fetching doctors...')
response = client.get('/api/doctors/', **headers)
print('doctors', response.status_code)
print(response.content.decode())

print('Fetching mappings...')
response = client.get('/api/mappings/', **headers)
print('mappings', response.status_code)
print(response.content.decode())

print('Fetching patient doctors...')
response = client.get(f'/api/mappings/{patient_id}/', **headers)
print('patient doctors', response.status_code)
print(response.content.decode())
