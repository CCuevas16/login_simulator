login_data = {
    'administrator' : {'username': 'admin','password': 'PASSWORD'},
    'general' : {'username': 'user','password': 'PASSWORD'}
}

def is_admin(role, password):
    return role == login_data['administrator']['username'] and password == login_data['administrator']['password']

def is_general(role, password):
    return role == login_data['general']['username'] and password == login_data['general']['password']

def login_attempt():
    return "admin", "PASSWORD"

user_credentials = login_attempt()

if is_admin(user_credentials[0], user_credentials[1]):
    print("Logged in as admin")
elif is_general(user_credentials[0], user_credentials[1]):
    print("Logged in as general")
else:
    print("Login failed")
