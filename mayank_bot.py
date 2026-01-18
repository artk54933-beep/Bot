<html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'><head><meta charset='utf-8'><title>Text To Word</title></head><body><p>import discord</p>
<p>import feedparser</p>
<p>import asyncio</p>
<p>&nbsp;</p>
<p>TOKEN = "MTQyNjU2OTkyMjQ4OTc0OTU0NA.Gjjfml.sTI--d7TWZftOR5Ew932X-waLGx-pwPyzD6qoo"</p>
<p>YOUTUBE_RSS = "https://youtube.com/@artk75"</p>
<p>DISCORD_CHANNEL_ID = 1462127537919496358 # replace with your channel ID</p>
<p>&nbsp;</p>
<p>intents = discord.Intents.default()</p>
<p>intents.members = True</p>
<p>client = discord.Client(intents=intents)</p>
<p>&nbsp;</p>
<p>last_video = None</p>
<p>&nbsp;</p>
<p>async def check_new_video():</p>
<p>&nbsp; &nbsp; global last_video</p>
<p>&nbsp; &nbsp; await client.wait_until_ready()</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; channel = client.get_channel(DISCORD_CHANNEL_ID)</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; while not client.is_closed():</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; feed = feedparser.parse(YOUTUBE_RSS)</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; latest = feed.entries[0]</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; video_title = latest.title</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; video_link = latest.link</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; if last_video != video_link:</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; last_video = video_link</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; embed = discord.Embed(</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; title="🔥 NEW VIDEO UPLOADED &mdash; MAYANK GAMERZ 🔥",</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; description=f"🎮 **{video_title}**\n\n▶️ Watch Now: {video_link}",</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; color=discord.Color.red()</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; )</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; embed.set_footer(text="Mayank Gamerz &bull; Mayank Network")</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; embed.set_thumbnail(url="https://yt3.googleusercontent.com/ytc/AGIKgqM5JfZQ0jV9Zf7uNQ=s900-c-k-c0x00ffffff-no-rj")</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; await channel.send("@everyone New video is live! 🚀", embed=embed)</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; # DM ALL MEMBERS</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; for member in channel.guild.members:</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; if not member.bot:</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; try:</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; dm_embed = discord.Embed(</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; title="🎬 New Mayank Gamerz Video!",</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; description=f"🔥 {video_title}\n\n▶️ Watch here: {video_link}",</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; color=discord.Color.blue()</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; )</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; dm_embed.set_footer(text="Made by Mayank Gamerz")</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; await member.send(embed=dm_embed)</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; except:</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; &nbsp; pass</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; await asyncio.sleep(300) # checks every 5 minutes</p>
<p>&nbsp;</p>
<p>@client.event</p>
<p>async def on_ready():</p>
<p>&nbsp; &nbsp; print(f"Logged in as {client.user}")</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; # ✅ SET CUSTOM STATUS</p>
<p>&nbsp; &nbsp; activity = discord.Activity(</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; type=discord.ActivityType.watching,</p>
<p>&nbsp; &nbsp; &nbsp; &nbsp; name="Made by Mayank Gamerz"</p>
<p>&nbsp; &nbsp; )</p>
<p>&nbsp; &nbsp; await client.change_presence(status=discord.Status.online, activity=activity)</p>
<p>&nbsp;</p>
<p>&nbsp;</p>
<p>&nbsp; &nbsp; client.loop.create_task(check_new_video())</p>
<p>&nbsp;</p>
<p>client.run(TOKEN)</p></body></html>