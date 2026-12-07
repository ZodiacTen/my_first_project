def greet(name):
    """Return a personalized greeting."""
    hour = int(input('What hour is it (0-23)? '))
    if hour < 12:
        return f'Good morning, {name}!'
    elif hour < 18:
        return f'Good afternoon, {name}!'
    else:
        return f'Good evening, {name}!'


name = input('What is your name? ')
print(greet(name))
