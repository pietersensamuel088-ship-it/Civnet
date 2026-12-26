# Civnet Bot

Discord welcome bot for the CIVNET Minecraft SMP server.

## Setup

1. Install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and set your bot token:
   ```env
   DISCORD_TOKEN=your_actual_bot_token
   ```
3. In the Discord Developer Portal:
   - Enable **Server Members Intent** under **Bot > Privileged Gateway Intents**.
   - Set **About Me** (bot bio) to `sa1nt.xyz` (Discord bots cannot change their own About Me bio via the API).
4. Run the bot:
   ```bash
   python main.py
   ```
