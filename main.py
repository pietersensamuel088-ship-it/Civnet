import logging
import os
import sys

import discord
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("civnet")

WELCOME_CHANNEL_ID = 1586118226012799076
RULES_CHANNEL_ID = 1586118349484597309
ANNOUNCEMENTS_CHANNEL_ID = 1586118363514409200
INTRO_CHANNEL_ID = 1586118800581984398

BOT_STATUS_TEXT = "sa1nt.xyz"
FOOTER_TEXT = "sa1nt.xyz/ttvrecod"

intents = discord.Intents.default()
intents.members = True

bot = discord.Client(intents=intents)


def build_welcome_embed(member: discord.Member) -> discord.Embed:
    description = (
        f"Welcome, {member.mention}!\n\n"
        "We're glad to have you join CIVNET — Civilization Network.\n"
        f"📜 Read through our community rules. (<#{RULES_CHANNEL_ID}>)\n\n"
        f"📢 Stay updated through our announcements. (<#{ANNOUNCEMENTS_CHANNEL_ID}>)\n\n"
        f"💬 Introduce yourself and meet the community. (<#{INTRO_CHANNEL_ID}>)\n"
        f"Welcome aboard, {member.mention}!"
    )
    embed = discord.Embed(
        title="🌐 WELCOME TO CIVNET!",
        description=description,
        color=discord.Color.from_rgb(56, 189, 248),
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(text=FOOTER_TEXT)
    return embed


@bot.event
async def on_ready() -> None:
    activity = discord.CustomActivity(name=BOT_STATUS_TEXT)
    await bot.change_presence(status=discord.Status.dnd, activity=activity)
    logger.info("Logged in as %s (ID: %s)", bot.user, bot.user.id if bot.user else "?")


@bot.event
async def on_member_join(member: discord.Member) -> None:
    channel = bot.get_channel(WELCOME_CHANNEL_ID)
    if channel is None:
        try:
            channel = await bot.fetch_channel(WELCOME_CHANNEL_ID)
        except (discord.NotFound, discord.Forbidden, discord.HTTPException) as exc:
            logger.error("Failed to fetch welcome channel %s: %s", WELCOME_CHANNEL_ID, exc)
            return

    if not isinstance(channel, discord.TextChannel):
        logger.error("Welcome channel %s is not a text channel", WELCOME_CHANNEL_ID)
        return

    embed = build_welcome_embed(member)
    try:
        await channel.send(embed=embed)
    except (discord.Forbidden, discord.HTTPException) as exc:
        logger.error("Failed to send welcome message for %s: %s", member, exc)


def main() -> None:
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token or token == "your_bot_token_here":
        logger.error("Missing DISCORD_TOKEN. Set it in C:\\Civnet\\.env (or .env on Proxmox).")
        sys.exit(1)

    bot.run(token)


if __name__ == "__main__":
    main()
