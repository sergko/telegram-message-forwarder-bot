import logging
import asyncio
from datetime import datetime, timedelta, timezone

from pyrogram import Client

# Import the configuration and chat mapping logic from the main bot
from bot import config, monitored_chats, chats_map

# Configure logging
logging.basicConfig(
    format="[%(levelname)s] %(message)s",
    level=logging.INFO
)

async def main():
    """Main function to perform the one-time message fetching."""
    
    logging.info("Initializing a temporary client for the manual run...")

    # Create a new, separate client instance for this script
    # This avoids event loop conflicts with the main bot client
    if config["pyrogram"].get("bot_token"):
        app = Client(
            name="manual_run_session",
            api_id=config["pyrogram"]["api_id"],
            api_hash=config["pyrogram"]["api_hash"],
            bot_token=config["pyrogram"]["bot_token"],
            in_memory=True  # Use an in-memory session for this temporary client
        )
    else:
        app = Client(
            name="manual_run_session",
            api_id=config["pyrogram"]["api_id"],
            api_hash=config["pyrogram"]["api_hash"],
            session_string=config["pyrogram"]["session_string"],
            in_memory=True
        )

    # Calculate the time window (last 15 minutes)
    time_window = datetime.now(timezone.utc) - timedelta(minutes=15)
    logging.info(f"Fetching messages since: {time_window.strftime('%Y-%m-%d %H:%M:%S %Z')}")

    # Use the client to fetch messages
    async with app:
        logging.info("Temporary client started.")
        for chat_id in monitored_chats:
            logging.info(f"--- Processing chat: {chat_id} ---")
            
            try:
                message_count = 0
                async for message in app.get_chat_history(chat_id, limit=100):
                    message_date_aware = message.date.replace(tzinfo=timezone.utc)
                    if message_date_aware < time_window:
                        break
                    
                    message_count += 1
                    logging.info(f"Found message {message.id} from {message.date.strftime('%H:%M:%S')}")
                    
                    print("-" * 20)
                    print(f"Message ID: {message.id}")
                    if message.text:
                        print(f"Text: {message.text}")
                    if message.caption:
                        print(f"Caption: {message.caption}")
                    print("-" * 20)

                    # Apply replacement rules from config
                    chat_config = chats_map.get(chat_id)
                    caption = message.caption
                    text = message.text

                    if chat_config and chat_config.get("replace"):
                        for old, new in chat_config["replace"].items():
                            if caption:
                                caption = caption.replace(old, new)
                            if text:
                                text = text.replace(old, new)

                    # Forward the message to all configured destinations
                    if chat_config:
                        for destination in chat_config.get("to", []):
                            logging.info(f"    -> Forwarding message {message.id} to {destination}")
                            
                            # Handle different message types correctly
                            if message.text:
                                # It's a text message, use send_message
                                await app.send_message(destination, text=text)
                            elif message.poll:
                                # Polls must be forwarded as-is
                                await message.forward(destination)
                            else:
                                # It's a media message, use copy with the caption
                                await message.copy(destination, caption=caption)

                if message_count == 0:
                    logging.info("No new messages found in the last 15 minutes for this chat.")

            except Exception as e:
                logging.error(f"An error occurred while processing chat {chat_id}: {e}")

    logging.info("\nRun finished. Messages have been forwarded.")

if __name__ == "__main__":
    asyncio.run(main())