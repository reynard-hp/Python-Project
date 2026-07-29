# ========
# Build a User Configuration Manager
# freeCodeCamp Python Project
# Implements Tuple and Dictionary methods to build a User Configuration Manager that allows user to manager their settings
# ========

test_settings = {
    "theme": "dark",
    "notifications": "enabled",
    "lower-resolution": "enabled"
}

def add_setting(settings, setting):
    lowered_setting = (setting[0].lower(), setting[1].lower())
    key, value = lowered_setting

    if key in settings:
        return f'Setting \'{key}\' already exists! Cannot add a new setting with this name.'
    
    settings[key] = value
    return f'Setting \'{key}\' added with value \'{value}\' successfully!'

def update_setting(settings, setting):
    lowered_setting = (setting[0].lower(), setting[1].lower())
    key, value = lowered_setting

    if key in settings:
        settings[key] = value
        return f'Setting \'{key}\' updated to \'{value}\' successfully!'
    
    return f'Setting \'{key}\' does not exist! Cannot update a non-existing setting.'

def delete_setting(settings, keys):
    key = keys.lower()

    if key in settings:
        settings.pop(key)
        return f'Setting \'{key}\' deleted successfully!'
    
    return 'Setting not found!'

def view_settings(settings):
    if not settings:
        return 'No settings available.'

    result = 'Current User Settings:\n'
    for key, value in settings.items():
        result += f'{key.capitalize()}: {value}\n'
    
    return result

print(add_setting(test_settings, ("color", "red")))
# print(add_setting(test_settings, ("Theme", "red")))

# print(update_setting(test_settings, ("theme", 'blue')))
# print(update_setting(test_settings, ("color", "red")))

# print(delete_setting(test_settings, "color"))
print()
print(view_settings(test_settings))