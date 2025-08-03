
# How to Get Telegram Credentials

This guide explains how to obtain the necessary credentials to configure and run the Telegram Message Forwarder Bot.

## 1. `api_id` and `api_hash`

These credentials are used to authorize your application with the Telegram API.

1.  Go to the [my.telegram.org](https://my.telegram.org) website and log in with your Telegram account.
2.  Navigate to the **"API development tools"** section.
3.  You will find your `api_id` and `api_hash` here. You may need to create a new application if you haven't already.

For a detailed walkthrough, you can refer to this guide: [Telegram API Keys](https://core.telegram.org/api/obtaining_api_id).

## 2. `bot_token`

A `bot_token` is a unique token that identifies your bot.

1.  Open Telegram and search for the **@BotFather** bot.
2.  Start a chat with BotFather and send the `/newbot` command.
3.  Follow the instructions to choose a name and username for your bot.
4.  BotFather will then provide you with your `bot_token`. Keep this token secure.

## 3. Chat IDs

You need the ID of the source and destination chats. The method to get the ID varies slightly depending on whether it's a private chat, group, or channel. You can use a bot like **@getidsbot** or **@MissRose_bot** for this.

1.  **Private Chat (User or your Saved Messages):**
    *   The Chat ID is the same as the User ID.
    *   Forward a message from the user to the ID bot to get their User ID.
    *   To get your own User ID, simply send the `/start` command to the ID bot.

2.  **Group:**
    *   Add the ID bot (e.g., `@getidsbot`) as a member to your group.
    *   The bot will immediately post a message containing the group's Chat ID.
    *   *Note: Group IDs are typically negative numbers (e.g., `-123456789`).*

3.  **Channel:**
    *   **Method 1: Forwarding a message (for any channel):**
        *   Forward any message from the channel to the ID bot.
        *   The bot will reply with the channel's Chat ID.
    *   **Method 2: Using the public username (for public channels):**
        *   If the channel is public (e.g., `t.me/channel_username`), you can send a command directly to an ID bot like `@MissRose_bot`.
        *   For example: `/id @channel_username` or `/id t.me/channel_username`.
    *   *Note: Channel IDs usually start with `-100` (e.g., `-1001234567890`).*

## 4. `session_string` (Optional)

A `session_string` allows the bot to act on your behalf as a user account, which is necessary for some actions like reading message history in certain chats.

If you need to use a `session_string` instead of a `bot_token`, you can generate one using a script. The original project documentation recommends using a service like Replit for this.

- **Generator:** [GenerateStringSession on Replit](https://repl.it/@subinps/GenerateStringSession)

Follow the instructions in the Replit project to generate your session string.

## 4.1. Generating a `session_string` with the provided script

This project includes a script to generate a `session_string` for a user account.

1.  **Make sure you have `pyrogram` installed:**

    ```bash
    pip install pyrogram
    ```

2.  **Run the `get_session.py` script:**

    ```bash
    python3 get_session.py
    ```

3.  **Follow the prompts:**

    *   The script will ask for your `api_id` and `api_hash`.
    *   You will then be prompted to enter your phone number, and Telegram will send you a verification code.
    *   After successful authentication, the script will print your `session_string` to the console.

4.  **Update your `config.toml`:**

    *   Copy the generated `session_string` and paste it into the `session_string` field in your `config.toml` file.
    *   **Important:** For the `session_string` to be used, you must comment out or remove the `bot_token` from your configuration, as they are mutually exclusive.