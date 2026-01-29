prueba= {'success': True, 'timestamp': 1769540647, 'base': 'EUR', 'date': '2026-01-27', 'rates': {'USD': 1.197663, 'MXN': 20.657673, 'BTC': 1.3604283e-05}}

print(prueba.get('rates'))# o tambien prueba['rates']
rates = prueba['rates']
print(f'USA: {rates['USD']}')
