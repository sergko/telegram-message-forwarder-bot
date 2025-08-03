import logging
import asyncio

# Import the existing bot app and configuration
from bot import app, chats_map

# Configure logging
logging.basicConfig(
    format="[%(levelname)s] %(message)s",
    level=logging.INFO
)

async def main():
    """Main function to clear all messages from destination chats."""
    
    # Identify all unique destination chats from the configuration
    destination_chats = set()
    for chat_config in chats_map.values():
        destinations = chat_config.get("to", [])
        destination_chats.update(destinations)

    if not destination_chats:
        logging.info("No destination chats found in config.toml. Nothing to clear.")
        return

    logging.warning("This script will permanently delete all messages from the following chats:")
    for chat_id in destination_chats:
        logging.warning(f"  - {chat_id}")
    
    # Confirmation prompt
    confirm = input("\nAre you sure you want to proceed? (yes/no): ")
    if confirm.lower() != 'yes':
        logging.info("Operation cancelled by user.")
        return

    async with app:
        logging.info("Client started...")
        for chat_id in destination_chats:
            logging.info(f"Processing chat: {chat_id}")
            try:
                # Get all message IDs from the chat history
                message_ids = [message.id async for message in app.get_chat_history(chat_id)]

                if not message_ids:
                    logging.info(f"  -> Chat {chat_id} is already empty.")
                    continue

                logging.info(f"  -> Found {len(message_ids)} messages to delete.")

                # Delete messages in batches of 100 (Telegram API limit)
                for i in range(0, len(message_ids), 100):
                    chunk = message_ids[i:i+100]
                    await app.delete_messages(chat_id=chat_id, message_ids=chunk)
                    logging.info(f"    - Deleted a batch of {len(chunk)} messages.")
                
                logging.info(f"Successfully cleared all messages from chat {chat_id}.")

            except Exception as e:
                logging.error(f"Could not clear chat {chat_id}. Reason: {e}")
                logging.warning("Please ensure the bot is an administrator in the chat with permission to delete messages.")

    logging.info("\nCleanup finished.")

if __name__ == "__main__":
    # Add a warning about the destructive nature of the script
    print("-" * 50)
    print("WARNING: This script is for clearing destination chats.")
    print("-" * 50)
    asyncio.run(main())
