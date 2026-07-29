# User Configuration Manager

**Implements Dictionaries and Tuples Method to build User Configuration Manager that allows user to manager their settings**

# User Configuration Manager

## Overview

A Python application that demonstrates the use of dictionaries and tuples to manage user configuration settings. The project provides functions to add, update, delete, and view user settings while ensuring consistent formatting and validation.

## Features

### Setting Management

- Add new settings using key-value pairs.
- Update existing settings.
- Delete settings by key.
- View all current user settings in a formatted list.

### Validation

- Convert all keys and values to lowercase for consistency.
- Prevent duplicate settings from being added.
- Prevent updates or deletions of non-existent settings.
- Return informative success and error messages for each operation.

## Output Format

- Display all settings under the heading `Current User Settings:`.
- Show each setting on a new line with the key capitalized.
- Return `No settings available.` when no settings exist.

### Example Output

```
Current User Settings:
Theme: dark
Notifications: enabled
Lower-resolution: enabled
Color: red
```
