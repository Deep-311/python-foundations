def greet(lang):
    if lang == 'en':
        return 'Hello'
    elif lang == 'es':
        return 'Hola'
    elif lang == 'fr':
        return 'Bonjour'
    else:
        return 'Hello'  # Default greeting

language = input("Enter language code (en/es/fr): ")
print(greet(), language)