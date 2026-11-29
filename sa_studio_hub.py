import os
import discord
from discord.ext import commands
from discord import ui

# ================= CONFIG =================
TOKEN = os.getenv("DISCORD")  # உன்னோட Discord Bot Token இங்க போடு
SERVER_NAME = "SA Studio Hub"

# டிக்கெட் புக் பண்ணும்போது ஆட்டோவா அனுப்ப வேண்டிய இமேஜ் ஃபைல் பெயர்கள்
# (இந்த இமேஜ் ஃபைல்களை இதே Python ஃபைல் இருக்குற ஃபோல்டர்ல வச்சுக்கோ)
PHOTO_PLANS_IMAGE = "photo_plans.png"      # Basic & Medium Plan இமேஜ்
VIDEO_PLANS_IMAGE = "video_plans.png"      # Video Editing Plans இமேஜ்
GAMES_BANNER_IMAGE = "sa_studio_banner.png" # SA.STUDIO Banner இமேஜ்
# ==========================================

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# 1. ரோல்ஸ் & பொறுப்புக்கு ஏத்த கலர் கோட்ஸ் (மேலிருந்து கீழாக Hierarchy)
ROLES_CONFIG = [
    ("◈・𝐎𝐰𝐧𝐞𝐫", 0xDC2626, discord.Permissions(administrator=True)),
    ("◈・𝐂𝐨-𝐎𝐰𝐧𝐞𝐫", 0xEF4444, discord.Permissions(administrator=True)),
    ("✦・𝐌𝐚𝐧𝐚𝐠𝐞𝐦𝐞𝐧𝐭", 0xF97316, discord.Permissions(
        manage_messages=True, moderate_members=True, kick_members=True,
        view_audit_log=True, mute_members=True, move_members=True
    )),
    ("✦・𝐌𝐨𝐝𝐬", 0xEAB308, discord.Permissions(
        manage_messages=True, moderate_members=True, kick_members=True, move_members=True
    )),
    ("▸・𝐒𝐭𝐚𝐟𝐟", 0x10B981, discord.Permissions(
        manage_messages=True, moderate_members=True, mute_members=True, move_members=True
    )),
    ("▸・𝐕𝐢𝐫𝐭𝐮𝐚𝐥 𝐒𝐭𝐚𝐟𝐟", 0x14B8A6, discord.Permissions(
        manage_messages=True, move_members=True
    )),
    ("▸・𝐓𝐫𝐢𝐚𝐥 𝐒𝐭𝐚𝐟𝐟", 0x06B6D4, discord.Permissions(
        manage_messages=True, move_members=True
    )),
    ("❖・𝐃𝐞𝐯𝐬 & 𝐁𝐮𝐢𝐥𝐝𝐞𝐫𝐬", 0x3B82F6, discord.Permissions.none()),
    ("❖・𝐂𝐨𝐧𝐭𝐞𝐧𝐭 𝐂𝐫𝐞𝐚𝐭𝐨𝐫", 0x8B5CF6, discord.Permissions.none()),
    ("❖・𝐘𝐨𝐮𝐓𝐮𝐛𝐞𝐫", 0xFF0000, discord.Permissions.none()),
    ("❖・𝐈𝐧𝐬𝐭𝐚", 0xEC4899, discord.Permissions.none()),
    ("❖・𝐄𝐝𝐢𝐭𝐨𝐫", 0xA855F7, discord.Permissions.none()),
    ("⬡・𝐒𝐌𝐏 𝐏𝐥𝐚𝐲𝐞𝐫𝐬", 0x22C55E, discord.Permissions.none()),
    ("🔞・𝟏𝟖+", 0xF43F5E, discord.Permissions.none()),
    ("🔰・𝟏𝟖-", 0x38BDF8, discord.Permissions.none()),
    ("・𝐌𝐞𝐦𝐛𝐞𝐫", 0xE5E7EB, discord.Permissions(
        view_channel=True, send_messages=True, read_message_history=True,
        connect=True, speak=True, attach_files=True, embed_links=True
    )),
    ("⚠・𝐖𝐚𝐫𝐧𝐢𝐧𝐠 𝟐", 0xEA580C, discord.Permissions.none()),
    ("⚠・𝐖𝐚𝐫𝐧𝐢𝐧𝐠 𝟏", 0xFACC15, discord.Permissions.none()),
    ("⛔・𝐁𝐚𝐧𝐧𝐞𝐝", 0x450A0A, discord.Permissions.none()),
    ("⚙・𝐁𝐨𝐭", 0x4B5563, discord.Permissions(
        manage_channels=True, manage_roles=True, manage_messages=True,
        embed_links=True, attach_files=True, connect=True, speak=True
    )),
]

# 2. சர்வர் செக்‌ஷன்ஸ் & சேனல்கள்
PUBLIC_CATEGORIES = {
    "📌 SA・INFO & GATEWAY": [
        ("│✦・verify-start", "Start here: Select your Age & Role to unlock the server"),
        ("│✦・welcome", "Welcome to SA Studio Hub | SA.EZHIL"),
        ("│✦・rules", "Server rules & community guidelines"),
        ("│✦・roles", "Member role assignments & updates"),
        ("│✦・announcements", "Official updates, streams & releases"),
        ("│✦・staff-application", "Apply to join the SA.STUDIO Staff team"),
        ("│✦・banned", "Warnings & Banned players/members list"),
    ],
    "🎮 SA・GAME ZONE": [
        ("│▸・game-chat", "Gaming discussions & squad chat"),
        ("│▸・smp-and-events", "SMP seasons (Maya Ulagam, Kumari Kandam, Oru Kal, Soul SMP) & events"),
        ("│▸・clips-and-screenshots", "Share gameplay clips & screenshots"),
    ],
    "🖼️ SA・PHOTO STUDIO": [
        ("│◈・photo-showcase", "Photopea & photo editing showcase"),
        ("│◈・thumbnails-posters", "Thumbnails, posters & graphic designs"),
        ("│◈・assets-and-tips", "Fonts, overlays & editing resources"),
    ],
    "🎬 SA・VIDEO STUDIO": [
        ("│◈・video-showcase", "CapCut & video editing showcase"),
        ("│◈・color-grading-lut", "DaVinci Resolve color grading & LUTs"),
        ("│◈・sfx-and-templates", "Sound effects, ringtones & edit templates"),
    ],
    "▶️ SA・YOUTUBE": [
        ("│▶・yt-announcements", "New YouTube uploads & ringtones"),
        ("│▶・live-alerts", "Gaming Life live stream notifications"),
        ("│▶・ideas-and-feedback", "Video ideas & community feedback"),
    ],
    "🖥️ SA・SERVERS": [
        ("│⬡・server-status", "Minecraft & game server status"),
        ("│⬡・server-updates", "Server patch notes & updates"),
    ],
    "🎫 SA・SUPPORT": [
        ("│❖・support-info", "How support & custom orders work"),
        ("│❖・book-ticket", "Book a ticket for Photo Editing, Video Editing, Games, or Others"),
    ],
}

VOICE_CATEGORIES = {
    "🔊 SA・VOICE & MUSIC": [
        "🔊 │♪・communication",
        "🎵 │♪・music",
    ]
}

OWNER_VAULT_CHANNELS = [
    ("│⬣・planning", "Owner planning & roadmap"),
    ("│⬣・support-tickets", "Support ticket tracking"),
    ("│⬣・bill-collecting", "Billing & payments"),
    ("│⬣・orders", "Client & project orders"),
    ("│⬣・arrangements", "Arrangements & schedules"),
    ("│⬣・personal-notes", "Owner private notes"),
]

LOGS_CHANNELS = [
    ("│⬣・logs", "Server moderation, ticket & activity logs"),
]


# ================= ONBOARDING / AUTO-ROLE VIEW =================
class OnboardingView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.user_selections = {}

    @ui.select(
        placeholder="Step 1: உங்களோட Age Group செலக்ட் பண்ணுங்க...",
        custom_id="sa_age_select",
        options=[
            discord.SelectOption(label="18+", value="🔞・𝟏𝟖+", description="18 வயதுக்கு மேல்"),
            discord.SelectOption(label="18-", value="🔰・𝟏𝟖-", description="18 வயதுக்கு கீழ்"),
        ]
    )
    async def age_select(self, interaction: discord.Interaction, select: ui.Select):
        self.user_selections.setdefault(interaction.user.id, {})["age"] = select.values[0]
        await interaction.response.send_message(
            f"✅ Age **{select.values[0]}** செலக்ட் பண்ணியாச்சு! இப்போ Step 2 செலக்ட் பண்ணுங்க.", ephemeral=True
        )

    @ui.select(
        placeholder="Step 2: நீங்க Gamer / Content Creator / Editor?",
        custom_id="sa_interest_select",
        options=[
            discord.SelectOption(label="Gamer (SMP Player)", value="⬡・𝐒𝐌𝐏 𝐏𝐥𝐚𝐲𝐞𝐫𝐬"),
            discord.SelectOption(label="Content Creator", value="❖・𝐂𝐨𝐧𝐭𝐞𝐧𝐭 𝐂𝐫𝐞𝐚𝐭𝐨𝐫"),
            discord.SelectOption(label="Editor", value="❖・𝐄𝐝𝐢𝐭𝐨𝐫"),
        ]
    )
    async def interest_select(self, interaction: discord.Interaction, select: ui.Select):
        self.user_selections.setdefault(interaction.user.id, {})["interest"] = select.values[0]
        await interaction.response.send_message(
            f"✅ Role **{select.values[0]}** செலக்ட் பண்ணியாச்சு! இப்போ **Finish Setup** அழுத்துங்க.", ephemeral=True
        )

    @ui.button(label="✅ Finish Setup & Unlock Server", style=discord.ButtonStyle.danger, custom_id="sa_finish_onboarding")
    async def finish_button(self, interaction: discord.Interaction, button: ui.Button):
        data = self.user_selections.get(interaction.user.id, {})
        if "age" not in data or "interest" not in data:
            await interaction.response.send_message(
                "⚠️ முதல்ல Step 1 (Age) மற்றும் Step 2 (Gamer/Creator/Editor) ரெண்டையும் செலக்ட் பண்ணுங்க!",
                ephemeral=True
            )
            return

        guild = interaction.guild
        member = interaction.user
        roles_to_add = []
        for r_name in [data["age"], data["interest"], "・𝐌𝐞𝐦𝐛𝐞𝐫"]:
            role = discord.utils.get(guild.roles, name=r_name)
            if role:
                roles_to_add.append(role)

        await member.add_roles(*roles_to_add)

        # Roles சேனல்ல மென்ஷன் பண்ணி போஸ்ட் பண்ணுதல்
        roles_ch = discord.utils.get(guild.text_channels, name="│✦・roles")
        if roles_ch:
            embed = discord.Embed(
                title="🎭 New Member Roles Assigned",
                description=f"{member.mention} க்கு கீழ்கண்ட ரோல்ஸ் கொடுக்கப்பட்டுள்ளது:\n• **{data['age']}**\n• **{data['interest']}**\n• **・𝐌𝐞𝐦𝐛𝐞𝐫**",
                color=0xDC2626
            )
            await roles_ch.send(content=member.mention, embed=embed)

        # Logs சேனல்ல பதிவு செய்தல்
        logs_ch = discord.utils.get(guild.text_channels, name="│⬣・logs")
        if logs_ch:
            await logs_ch.send(f"📋 **[ONBOARDING]** {member.mention} completed setup: `{data['age']}`, `{data['interest']}`")

        await interaction.response.send_message(
            "🎉 செட்டப் முடிஞ்சது! **SA Studio Hub** சேனல்கள் எல்லாம் உங்களுக்கு ஓபன் ஆயிடுச்சு!", ephemeral=True
        )


# ================= TICKET SYSTEM VIEW =================
class TicketCategorySelect(ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Photo Editing", description="Photo edits, thumbnails & plans", emoji="🖼️"),
            discord.SelectOption(label="Video Editing", description="Video edits, grading & plans", emoji="🎬"),
            discord.SelectOption(label="Games", description="Minecraft SMP & Gaming support", emoji="🎮"),
            discord.SelectOption(label="Others", description="General help or custom inquiry", emoji="📌"),
        ]
        super().__init__(placeholder="உங்களுக்கு எந்த மாதிரி Ticket வேணும்னு செலக்ட் பண்ணுங்க...", options=options, custom_id="sa_ticket_select")

    async def callback(self, interaction: discord.Interaction):
        choice = self.values[0]
        guild = interaction.guild
        user = interaction.user

        # 5 ஸ்டாஃப் ரோல்ஸ் எடுக்கிறோம்
        staff_role_names = [
            "◈・𝐎𝐰𝐧𝐞𝐫",
            "◈・𝐂𝐨-𝐎𝐰𝐧𝐞𝐫",
            "▸・𝐒𝐭𝐚𝐟𝐟",
            "▸・𝐕𝐢𝐫𝐭𝐮𝐚𝐥 𝐒𝐭𝐚𝐟𝐟",
            "▸・𝐓𝐫𝐢𝐚𝐥 𝐒𝐭𝐚𝐟𝐟",
        ]
        staff_roles = [discord.utils.get(guild.roles, name=n) for n in staff_role_names]
        staff_roles = [r for r in staff_roles if r is not None]

        # டிக்கெட் சேனல் பெர்மிஷன்ஸ்
        overwrites = {
            guild.default_role: discord.PermissionOverwrite(view_channel=False),
            user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True, attach_files=True),
            guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True),
        }
        for r in staff_roles:
            overwrites[r] = discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)

        support_cat = discord.utils.get(guild.categories, name="🎫 SA・SUPPORT")
        ticket_name = f"ticket-{choice.lower().replace(' ', '-')}-{user.name}".lower()[:90]
        ticket_ch = await guild.create_text_channel(ticket_name, category=support_cat, overwrites=overwrites)

        # அஞ்சு ஸ்டாஃப் ரோல்ஸையும் மென்ஷன் பண்ற டெக்ஸ்ட்
        mentions = " ".join(r.mention for r in staff_roles)
        embed = discord.Embed(
            title=f"🎫 SA.STUDIO Ticket — {choice}",
            description=f"வணக்கம் {user.mention}! உங்க **{choice}** டிக்கெட் ஓபன் ஆயிடுச்சு.\nநம்ம டீம் சீக்கிரமே உங்களை அட்டென்ட் பண்ணுவாங்க.",
            color=0xDC2626
        )

        # ஆப்ஷனுக்கு ஏத்த ஆட்டோ இமேஜ் / பேனர் செண்டிங்
        file_to_send = None
        if choice == "Photo Editing" and os.path.exists(PHOTO_PLANS_IMAGE):
            file_to_send = discord.File(PHOTO_PLANS_IMAGE)
            embed.add_field(name="📋 Photo Editing Plans", value="Basic & Medium Plans கீழே அட்டாச் செய்யப்பட்டுள்ளது.", inline=False)
        elif choice == "Video Editing" and os.path.exists(VIDEO_PLANS_IMAGE):
            file_to_send = discord.File(VIDEO_PLANS_IMAGE)
            embed.add_field(name="📋 Video Editing Plans", value="Video Editing Plans கீழே அட்டாச் செய்யப்பட்டுள்ளது.", inline=False)
        elif choice == "Games" and os.path.exists(GAMES_BANNER_IMAGE):
            file_to_send = discord.File(GAMES_BANNER_IMAGE)

        if file_to_send:
            await ticket_ch.send(content=f"{user.mention} | {mentions}", embed=embed, file=file_to_send)
        else:
            await ticket_ch.send(content=f"{user.mention} | {mentions}", embed=embed)

        # Logs-ல பதிவு
        logs_ch = discord.utils.get(guild.text_channels, name="│⬣・logs")
        if logs_ch:
            await logs_ch.send(f"🎫 **[TICKET OPENED]** {ticket_ch.mention} by {user.mention} | Category: **{choice}**")

        await interaction.response.send_message(f"✅ உங்க டிக்கெட் உருவாக்கப்பட்டது: {ticket_ch.mention}", ephemeral=True)


class TicketPanelView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(TicketCategorySelect())


# ================= EVENTS & MODERATION COMMANDS =================
@bot.event
async def on_ready():
    bot.add_view(OnboardingView())
    bot.add_view(TicketPanelView())
    print(f"✅ Logged in as {bot.user} | SA Studio Hub System Ready!")

@bot.event
async def on_member_join(member: discord.Member):
    guild = member.guild
  welcome_ch = discord.utils.get(guild.text_channels, name="|✦ · welcome")
    if welcome_ch:
        verify_ch = discord.utils.get(guild.text_channels, name="|✦ · verify-start")
        rules_ch = discord.utils.get(guild.text_channels, name="rules")
        chat_ch = discord.utils.get(guild.text_channels, name="general")

        verify_mention = verify_ch.mention if verify_ch else "#verify-start"
        rules_mention = rules_ch.mention if rules_ch else "#rules"
        chat_mention = chat_ch.mention if chat_ch else "#general"

        embed = discord.Embed(
            description=(
                f"🌿 **WELCOME TO SA STUDIO HUB**\n"
                f"╭───〔 🌿 **WELCOME** 🌿 〕───╮\n\n"
                f"✨ **HEY, {member.mention}!** ✨\n"
                f"❤️ **WELCOME TO OUR WORLD** ❤️\n\n"
                f"🎬 **EDIT • CREATE • DESIGN**\n"
                f"⚡ **BUILD • EXPLORE • LEVEL UP**\n\n"
                f"╰────────────────────╯\n\n"
                f"📜 · **RULES** → {rules_mention}\n"
                f"✅ · **VERIFY** → {verify_mention}\n"
                f"💬 · **CHAT** → {chat_mention}\n"
                f"🎮 · **STUDIO** → **SA.STUDIO | SA.EZHIL**\n\n"
                f"────────────────────\n\n"
                f"🌱 **MEET NEW CREATORS**\n"
                f"💎 **CRAFT YOUR OWN STYLE**\n"
                f"🔥 **BE PART OF THE JOURNEY**\n\n"
                f"❤️ **GLAD TO HAVE YOU HERE!** ❤️\n"
                f"✨ **LET THE FUN BEGIN!** ✨"
            ),
            color=0xDC2626
        )

        banner_file = None
        if os.path.exists(GAMES_BANNER_IMAGE):
            banner_file = discord.File(GAMES_BANNER_IMAGE, filename=GAMES_BANNER_IMAGE)
            embed.set_image(url=f"attachment://{GAMES_BANNER_IMAGE}")

        embed.set_footer(text="SA.STUDIO • SA.EZHIL Community")

        if banner_file:
            await welcome_ch.send(
                content=f"👑 Welcome to SA Studio Hub! {member.mention}",
                embed=embed,
                file=banner_file
            )
        else:
            await welcome_ch.send(
                content=f"👑 Welcome to SA Studio Hub! {member.mention}",
                embed=embed
            )

    logs_ch = discord.utils.get(guild.text_channels, name="|⬣ · logs")

    logs_ch = discord.utils.get(guild.text_channels, name="│⬣・logs")
    if logs_ch:
        await logs_ch.send(f"📥 **[JOIN]** {member.mention} (`{member.id}`) joined the server.")

@bot.event
async def on_message_delete(message: discord.Message):
    if message.author.bot or not message.guild:
        return
    logs_ch = discord.utils.get(message.guild.text_channels, name="│⬣・logs")
    if logs_ch:
        await logs_ch.send(f"🗑️ **[MSG DELETED]** in {message.channel.mention} by {message.author.mention}: `{message.content}`")

# Warning 1 Command: !warn1 @user reason
@bot.command()
@commands.has_permissions(manage_messages=True)
async def warn1(ctx, member: discord.Member, *, reason="No reason provided"):
    role = discord.utils.get(ctx.guild.roles, name="⚠・𝐖𝐚𝐫𝐧𝐢𝐧𝐠 𝟏")
    if role:
        await member.add_roles(role)
    banned_ch = discord.utils.get(ctx.guild.text_channels, name="│✦・banned")
    logs_ch = discord.utils.get(ctx.guild.text_channels, name="│⬣・logs")
    msg = f"⚠️ **Warning 1 for {member.mention}** | Reason: `{reason}` | By: {ctx.author.mention}"
    if banned_ch:
        await banned_ch.send(msg)
    if logs_ch:
        await logs_ch.send(msg)
    await ctx.send(f"✅ Warning 1 issued to {member.mention}.")

# Warning 2 Command: !warn2 @user reason
@bot.command()
@commands.has_permissions(manage_messages=True)
async def warn2(ctx, member: discord.Member, *, reason="No reason provided"):
    role = discord.utils.get(ctx.guild.roles, name="⚠・𝐖𝐚𝐫𝐧𝐢𝐧𝐠 𝟐")
    if role:
        await member.add_roles(role)
    banned_ch = discord.utils.get(ctx.guild.text_channels, name="│✦・banned")
    logs_ch = discord.utils.get(ctx.guild.text_channels, name="│⬣・logs")
    msg = f"🚨 **Warning 2 for {member.mention}** | Reason: `{reason}` | By: {ctx.author.mention}"
    if banned_ch:
        await banned_ch.send(msg)
    if logs_ch:
        await logs_ch.send(msg)
    await ctx.send(f"✅ Warning 2 issued to {member.mention}.")

# Ban Command: !banuser @user reason
@bot.command()
@commands.has_permissions(ban_members=True)
async def banuser(ctx, member: discord.Member, *, reason="Violation of rules"):
    banned_ch = discord.utils.get(ctx.guild.text_channels, name="│✦・banned")
    logs_ch = discord.utils.get(ctx.guild.text_channels, name="│⬣・logs")
    msg = f"⛔ **Banned: {member.mention}** (`{member.name}`) | Reason: `{reason}` | By: {ctx.author.mention}"
    if banned_ch:
        await banned_ch.send(msg)
    if logs_ch:
        await logs_ch.send(msg)
    await member.ban(reason=reason)
    await ctx.send(f"⛔ {member.mention} has been banned and listed in `│✦・banned`.")

# Close Ticket Command: !close
@bot.command()
@commands.has_permissions(manage_messages=True)
async def close(ctx):
    if ctx.channel.name.startswith("ticket-"):
        logs_ch = discord.utils.get(ctx.guild.text_channels, name="│⬣・logs")
        if logs_ch:
            await logs_ch.send(f"🔒 **[TICKET CLOSED]** `{ctx.channel.name}` closed by {ctx.author.mention}")
        await ctx.send("🔒 Ticket closing in 3 seconds...")
        await ctx.channel.delete()


# ================= MASTER SERVER BUILDER COMMAND =================
@bot.command()
@commands.has_permissions(administrator=True)
async def build_sa_hub(ctx):
    guild = ctx.guild
    await ctx.send("⚙️ **SA Studio Hub** உருவாக்கப்படுகிறது... கொஞ்சம் வெயிட் பண்ணுங்க!")

    # 1. Server Name செட் பண்ணுதல்
    await guild.edit(name=SERVER_NAME)

    # 2. Roles உருவாக்குதல் (கீழிருந்து மேலாக கிரியேட் பண்ணா ஹைரார்க்கி கரெக்டா வரும்)
    created_roles = {}
    for role_name, color_hex, perms in reversed(ROLES_CONFIG):
        existing = discord.utils.get(guild.roles, name=role_name)
        if existing:
            await existing.edit(colour=discord.Colour(color_hex), permissions=perms, hoist=True)
            created_roles[role_name] = existing
        else:
            r = await guild.create_role(
                name=role_name, colour=discord.Colour(color_hex), permissions=perms, hoist=True
            )
            created_roles[role_name] = r

    member_role = created_roles.get("・𝐌𝐞𝐦𝐛𝐞𝐫")
    owner_role = created_roles.get("◈・𝐎𝐰𝐧𝐞𝐫")
    co_owner_role = created_roles.get("◈・𝐂𝐨-𝐎𝐰𝐧𝐞𝐫")
    mgmt_role = created_roles.get("✦・𝐌𝐚𝐧𝐚𝐠𝐞𝐦𝐞𝐧𝐭")

    # 3. பொதுவான சேனல்கள் (Member ரோல் இருந்தா மட்டுமே தெரியும் - Onboarding முடிஞ்ச பிறகு)
    member_only_overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        member_role: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
        guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True),
    }

    for cat_name, channels in PUBLIC_CATEGORIES.items():
        category = discord.utils.get(guild.categories, name=cat_name)
        if not category:
            category = await guild.create_category(cat_name, overwrites=member_only_overwrites)
        else:
            await category.edit(overwrites=member_only_overwrites)

        for ch_name, topic in channels:
            ch = discord.utils.get(guild.text_channels, name=ch_name)
            if not ch:
                ch = await guild.create_text_channel(ch_name, category=category, topic=topic)

            # சிறப்பு சேனல் பெர்மிஷன்ஸ்
            if ch_name == "│✦・verify-start":
                # புதுசா வர்ற எல்லாருக்கும் இது மட்டும் முதல்ல தெரியும்
                await ch.set_permissions(guild.default_role, view_channel=True, send_messages=False, read_message_history=True)
            elif ch_name == "│✦・banned":
                # எல்லாரும் பாக்கலாம், ஆனா Owner, Co-Owner, Management மட்டும் மெசேஜ் போடலாம்
                banned_ow = {
                    guild.default_role: discord.PermissionOverwrite(view_channel=False),
                    member_role: discord.PermissionOverwrite(view_channel=True, send_messages=False, read_message_history=True),
                    owner_role: discord.PermissionOverwrite(view_channel=True, send_messages=True),
                    co_owner_role: discord.PermissionOverwrite(view_channel=True, send_messages=True),
                    mgmt_role: discord.PermissionOverwrite(view_channel=True, send_messages=True),
                    guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True),
                }
                await ch.edit(overwrites=banned_ow)
            elif ch_name in ["│✦・welcome", "│✦・rules", "│✦・roles", "│✦・announcements", "│❖・support-info", "│❖・book-ticket"]:
                await ch.set_permissions(member_role, view_channel=True, send_messages=False, read_message_history=True)

    # 4. Voice & Music சேனல்கள்
    vc_overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        member_role: discord.PermissionOverwrite(view_channel=True, connect=True, speak=True),
        guild.me: discord.PermissionOverwrite(view_channel=True, connect=True, speak=True),
    }
    for cat_name, vcs in VOICE_CATEGORIES.items():
        vc_cat = discord.utils.get(guild.categories, name=cat_name)
        if not vc_cat:
            vc_cat = await guild.create_category(cat_name, overwrites=vc_overwrites)
        for vc_name in vcs:
            if not discord.utils.get(guild.voice_channels, name=vc_name):
                await guild.create_voice_channel(vc_name, category=vc_cat)

    # 5. Owner Private Vault (Owner-க்கு மட்டும் பர்மிஷன்)
    owner_only_ow = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        owner_role: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
        guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True),
    }
    vault_cat = discord.utils.get(guild.categories, name="🔒 SA・PRIVATE VAULT")
    if not vault_cat:
        vault_cat = await guild.create_category("🔒 SA・PRIVATE VAULT", overwrites=owner_only_ow)
    for ch_name, topic in OWNER_VAULT_CHANNELS:
        if not discord.utils.get(guild.text_channels, name=ch_name):
            await guild.create_text_channel(ch_name, category=vault_cat, topic=topic, overwrites=owner_only_ow)

    # 6. Logs செக்‌ஷன் (Owner, Co-Owner, Management-க்கு தெரியும்)
    logs_ow = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        owner_role: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
        co_owner_role: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
        mgmt_role: discord.PermissionOverwrite(view_channel=True, send_messages=False, read_message_history=True),
        guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True),
    }
    logs_cat = discord.utils.get(guild.categories, name="📜 SA・LOGS")
    if not logs_cat:
        logs_cat = await guild.create_category("📜 SA・LOGS", overwrites=logs_ow)
    for ch_name, topic in LOGS_CHANNELS:
        if not discord.utils.get(guild.text_channels, name=ch_name):
            await guild.create_text_channel(ch_name, category=logs_cat, topic=topic, overwrites=logs_ow)

    # 7. Verification / Onboarding Panel & Ticket Panel போஸ்ட் செய்தல்
    verify_ch = discord.utils.get(guild.text_channels, name="│✦・verify-start")
    if verify_ch:
        v_embed = discord.Embed(
            title="🔐 SA Studio Hub — Member Verification",
            description="கீழே இருக்குற **Step 1 (Age)** & **Step 2 (Role)** செலக்ட் பண்ணி **Finish Setup** அழுத்தினா உங்களுக்கு எல்லா சேனல்ஸும் ஓபன் ஆகும்!",
            color=0xDC2626
        )
        await verify_ch.send(embed=v_embed, view=OnboardingView())

    ticket_ch = discord.utils.get(guild.text_channels, name="│❖・book-ticket")
    if ticket_ch:
        t_embed = discord.Embed(
            title="🎫 SA.STUDIO Support & Order Tickets",
            description="உங்களுக்கு எந்த சர்வீஸ் வேணுமோ கீழே இருக்குற மெனுவுல செலக்ட் பண்ணி **Ticket** ஓபன் பண்ணுங்க:\n• **Photo Editing**\n• **Video Editing**\n• **Games**\n• **Others**",
            color=0xDC2626
        )
        await ticket_ch.send(embed=t_embed, view=TicketPanelView())

    await ctx.send("✅ **SA Studio Hub** 100% அக்யூரேட்டா ரெடி ஆயிடுச்சு! இப்போ **Server Settings > Server Template** போய் உன்னோட டெம்ப்ளேட் லிங்க் ஜெனரேட் பண்ணிக்கோ.")

bot.run(TOKEN)
