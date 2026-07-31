# Hash Table

**Implements Hash Table in Python**

## Overview

# Hash Table Implementation

**Implements Hash Table Data Structure from Scratch to store, retrieve, and delete key-value pairs using a custom hashing function**

# Hash Table Implementation

## Overview

A Python application that demonstrates the implementation of a hash table data structure from scratch. The project uses a custom hashing function that calculates hash values by summing the Unicode values of each character in a key. The generated hash value is used to store, retrieve, and remove key-value pairs efficiently.

## Features

### Hash Table Management

- Create a hash table using a collection dictionary to store key-value pairs.
- Add new key-value pairs using a custom hash function.
- Retrieve values associated with a specific key.
- Remove existing key-value pairs from the hash table.
- Handle multiple keys that produce the same hash value using nested dictionaries.

### Hash Function

- Accept string keys as input.
- Calculate hash values by summing the Unicode values of each character using the `ord()` function.
- Use the computed hash value as the index for storing and accessing data.

### Collision Handling

- Store multiple key-value pairs under the same hash value when collisions occur.
- Maintain separate key-value pairs inside the same nested dictionary to prevent data overwriting.

### Validation

- Return `None` when attempting to lookup a key that does not exist.
- Prevent errors when removing non-existent keys.
- Preserve existing data when multiple keys share the same hash value.

## Data Structure Format

- Store hash values as keys in the main collection dictionary.
- Store original key-value pairs inside nested dictionaries.

### Example Structure

```
{
    424: {
        'golf': 'sport'
    },
    412: {
        'dear': 'friend',
        'read': 'book'
    }
}
```
