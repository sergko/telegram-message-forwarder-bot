import toml
from pyrogram import Client

print("Reading api_id and api_hash from config.toml...")

try:
    # Load the configuration from the .toml file
    with open('../../config.toml', 'r') as f:
        config = toml.load(f)

    # Get the api_id and api_hash from the loaded config
    api_id = config['pyrogram']['api_id']
    api_hash = config['pyrogram']['api_hash']

    print("Successfully read credentials.")

except FileNotFoundError:
    print("Error: config.toml not found. Please ensure the file exists.")
    exit()
except KeyError:
    print("Error: api_id or api_hash not found in config.toml under the [pyrogram] section.")
    exit()


# Use the credentials to generate the session string
with Client("my_account", api_id, api_hash) as app:
    print("\nYour session string is:\n")
    print(app.export_session_string())
    print("\nCopy this string and paste it into the session_string field in your config.toml file.")
