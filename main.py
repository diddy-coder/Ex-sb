# EXECUTER BY LAP
# Do not skid this shit
# credit : lappy
import discord
from discord.ext import commands
import asyncio
import os
import time
import datetime
import requests
import tls_client
import json
import websockets
import aiohttp
import random
import threading
from colorama import Fore, Style, init


# DEF FUNC
def get_live_build_number():
    try:
        files = extract_asset_files()
        for file in files:
            build_url = f"https://discord.com{file}"
            response = requesters.get(build_url)
            if "buildNumber" in response.text:
                build_number = response.text.split('build_number:"')[1].split('"')[0]
                return int(build_number)
        return None
    except Exception as e:
        return None


cached_xsuper = None

def getxsuper():
    global cached_xsuper
    if cached_xsuper:
        return cached_xsuper
    os = platform.system()
    browser = "Discord Client"
    osarch = platform.architecture()[0]
    if osarch == '64bit':
        osarch = 'x64'
    elif osarch == '32bit':
        osarch = 'x32'
    current_locale = locale.getdefaultlocale()[0]
    try:
        syslocale = current_locale.replace("_", "-")
    except:
        syslocale = "en-GB"
    osver = platform.version()
    cbuild = get_live_build_number()
    x = {"os":os,"client_build_number":cbuild, "os_version":osver, "system_locale":syslocale,"browser":browser}
    json_str = json.dumps(x)
    xsuper = base64.b64encode(json_str.encode()).decode()
    cached_xsuper = xsuper
    return xsuper

def MassThread(ctx, maxamount):
    while maxamount >= 0:
        r = requests.post(
            f"https://canary.discord.com/api/v9/channels/{ctx.channel.id}/threads",
            json={
                "name": f"RAIDED BY LAPPY OLOLOLOLLOLLOLLOLOLOOL",
                "type": 11,
                "auto_archive_duration": 60,
                "location": "Slash Command"
            },
            headers={"Authorization": config['token']})
        if r.status_code != int(201):
            print(f"{r.json()}")
            if r.json()['retry_after'] >= 200:
                print(f"more 200s.")
                break
        elif r.status_code == int(404):
            print(f"Channel deleted")
            break
        elif r.status_code == int(429):
            print(f"API BAN :(")
            break
        else:
            print(f"Done")
            maxamount - 1
        continue



def load_cogs() -> None:
    """Load all cogs from the cogs folder."""
    cogs_folder = 'cogs'
    for filename in os.listdir(cogs_folder):
        if filename.endswith('.py'):
            try:
                bot.load_extension(f'{cogs_folder}.{filename[:-3]}')
                print(f'Cog :{Fore.LIGHTMAGENTA_EX}{filename} loaded')
            except Exception as e:
                print(f'{Fore.RED}Failed to load {filename}: {str(e)}')

CONFIG_FILE = 'config.json'


# Create config.json if not exists
def create_config():
    if not os.path.exists(CONFIG_FILE):
        TOKEN = input("Enter your token: ")
        PREFIX = input("Enter your prefix: ")
        with open(CONFIG_FILE, 'w') as f:
            json.dump({"TOKEN": TOKEN, "PREFIX": PREFIX}, f, indent=4)

def load_config():
    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)
create_config()
config = load_config()
intents = discord.Intents.default()
intents = discord.Intents.all()
bot = commands.Bot(command_prefix=config['PREFIX'], self_bot=True, intents=intents)
bot.remove_command('help')
TOKEN = config['TOKEN']

PREFIX = config['PREFIX']

@bot.event
async def on_ready():
    token = bot.http.token
    user = bot.user
    load_cogs()

    # Get server count
    guild_count = len(bot.guilds)

    # Get friend count
    headers = {"Authorization": token}
    try:
        r = requests.get("https://discord.com/api/v9/users/@me/relationships", headers=headers)
        friends = [u for u in r.json() if u.get("type") == 1]
        friend_count = len(friends)
    except:
        friend_count = 0

    ascii_art = f"""{Fore.YELLOW}
▓█████ ▒██   ██▒      ██▒   █▓ ██▓ ██▀███   █    ██   ██████      ▓█████ ▒███████▒
▓█   ▀ ▒▒ █ █ ▒░     ▓██░   █▒▓██▒▓██ ▒ ██▒ ██  ▓██▒▒██    ▒      ▓█   ▀ ▒ ▒ ▒ ▄▀░
▒███   ░░  █   ░      ▓██  █▒░▒██▒▓██ ░▄█ ▒▓██  ▒██░░ ▓██▄        ▒███   ░ ▒ ▄▀▒░ 
▒▓█  ▄  ░ █ █ ▒        ▒██ █░░░██░▒██▀▀█▄  ▓▓█  ░██░  ▒   ██▒     ▒▓█  ▄   ▄▀▒   ░
░▒████▒▒██▒ ▒██▒ ██▓    ▒▀█░  ░██░░██▓ ▒██▒▒▒█████▓ ▒██████▒▒ ██▓ ░▒████▒▒███████▒
░░ ▒░ ░▒▒ ░ ░▓ ░ ▒▓▒    ░ ▐░  ░▓  ░ ▒▓ ░▒▓░░▒▓▒ ▒ ▒ ▒ ▒▓▒ ▒ ░ ▒▓▒ ░░ ▒░ ░░▒▒ ▓░▒░▒
 ░ ░  ░░░   ░▒ ░ ░▒     ░ ░░   ▒ ░  ░▒ ░ ▒░░░▒░ ░ ░ ░ ░▒  ░ ░ ░▒   ░ ░  ░░░▒ ▒ ░ ▒
   ░    ░    ░   ░        ░░   ▒ ░  ░░   ░  ░░░ ░ ░ ░  ░  ░   ░      ░   ░ ░ ░ ░ ░
   ░  ░ ░    ░    ░        ░   ░     ░        ░           ░    ░     ░  ░  ░ ░    
                  ░       ░                                    ░         ░        
"""
    info_box = f"""{Fore.RED}
║ PREFIX    {Fore.YELLOW}| {PREFIX}                      {Fore.RED}
║ SERVERS   {Fore.YELLOW}| {guild_count}                      {Fore.RED}
║ FRIENDS   {Fore.YELLOW}| {friend_count}                      {Fore.RED}
║ CREATOR   {Fore.YELLOW}| @lappy x @social                   {Fore.RED}
╚════════════════════════════════════
{Style.RESET_ALL}
"""


    os.system("cls")
    print(ascii_art)
    print(info_box)

# COLORS

black = "\033[30m"
red = "\033[31m"
green = "\033[32m"
yellow = "\033[33m"
blue = "\033[34m"
magenta = "\033[35m"
cyan = "\033[36m"
white = "\033[37m"
reset = "\033[0m"  
pink = "\033[38;2;255;192;203m"
white = "\033[37m"
blue = "\033[34m"
black = "\033[30m"
light_green = "\033[92m" 
light_yellow = "\033[93m" 
light_magenta = "\033[95m" 
light_cyan = "\033[96m"  
light_blue = "\033[94m"  


# GLOBAL FUNC
autofill_active = False
gc_tasks = {}
manual_message_ids = set()
kill_tasks = {}
autoreply_tasks = {}
arm_tasks = {}
outlast_tasks = {}
status_changing_task = None
bold_mode = False
cord_user = False
cord_mode = False
pl_task = None
autopress_messages = {}
autopress_status = {}
autoreact_users = {}
dreact_users = {} 
autokill_messages = {}
autokill_status = {}
auto_react_targets = {}
alt_react_targets = {}
death_tasks = {}
untouchable_tasks = {}
gc_name_counter = {}
song_queue = []
current_playback = None
paused = False
ugc_task = None
unused_names = []  # Will reset from self_gcname if empty
ldr_task = None
ldr_tasks = {}  
protection_running = False
protection_messages = []
protection_groupchat = []
protection_tasks = {}
afk_checking = False
stopper = False

rpc_task = None
rpc_all_tasks = {}
session = None
running = False
reacting = False
reacting_alt = False
reacting_task = None
autoreplies = [
    "your my weakest jr btw",
    "idk at all",
    "fat nosed loser",
    "ILL CUT YOUR HEAD OFF AND HANG IT AS MY TROPHY LMFAO",
    "YO PEDO IM RIGHT HERE",
    "COME GET YOUR HEAD CHOPPED OFF",
    "ill hoe you forever",
    "your my bitch and sadly i wont stop for that LOOOL",
    "yo i cucked your mom and you got excited",
    "i killed your dad and you got happy",
    "i raped your sister and you got excited"
]

autopin_targets = {}  # Dict: {channel_id: user_id}
autopin_enabled = set()

ss_folder = "ss"
os.makedirs(ss_folder, exist_ok=True)
start_time = datetime.datetime.utcnow()

autopin_targets = {}  # Dict: {channel_id: user_id}
autopin_enabled = set()

active_tasks = {}


# COMMANDS
@bot.command()
async def menu(ctx):
    await ctx.send(f"""
```
⠀⠀⠀⠀⢀⡠⠤⠔⢲⢶⡖⠒⠤⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⣠⡚⠁⢀⠀⠀⢄⢻⣿⠀⠀⠀⡙⣷⢤⡀⠀⠀⠀⠀⠀⠀
⠀⡜⢱⣇⠀⣧⢣⡀⠀⡀⢻⡇⠀⡄⢰⣿⣷⡌⣢⡀⠀⠀⠀⠀
⠸⡇⡎⡿⣆⠹⣷⡹⣄⠙⣽⣿⢸⣧⣼⣿⣿⣿⣶⣼⣆⠀⠀⠀
⣷⡇⣷⡇⢹⢳⡽⣿⡽⣷⡜⣿⣾⢸⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀
⣿⡇⡿⣿⠀⠣⠹⣾⣿⣮⠿⣞⣿⢸⣿⣛⢿⣿⡟⠯⠉⠙⠛⠓
⣿⣇⣷⠙⡇⠀⠁⠀⠉⣽⣷⣾⢿⢸⣿⠀⢸⣿⢿⠀⠀⠀⠀⠀
⡟⢿⣿⣷⣾⣆⠀⠀⠘⠘⠿⠛⢸⣼⣿⢖⣼⣿⠘⡆⠀⠀⠀⠀
⠃⢸⣿⣿⡘⠋⠀⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⣿⡆⠇⠀⠀⠀⠀@LAPPY
⠀⢸⡿⣿⣇⠀⠈⠀⠤⠀⠀⢀⣿⣿⣿⣿⣿⣿⣧⢸⠀⠀⠀⠀
⠀⠈⡇⣿⣿⣷⣤⣀⠀⣀⠔⠋⣿⣿⣿⣿⣿⡟⣿⡞⡄⠀⠀⠀
⠀⠀⢿⢸⣿⣿⣿⣿⣿⡇⠀⢠⣿⡏⢿⣿⣿⡇⢸⣇⠇⠀⠀⠀
⠀⠀⢸⡏⣿⣿⣿⠟⠋⣀⠠⣾⣿⠡⠀⢉⢟⠷⢼⣿⣿⠀⠀⠀
⠀⠀⠈⣷⡏⡱⠁⠀⠊⠀⠀⣿⣏⣀⡠⢣⠃⠀⠀⢹⣿⡄⠀⠀
⠀⠀⠘⢼⣿⠀⢠⣤⣀⠉⣹⡿⠀⠁⠀⡸⠀⠀⠀⠈⣿⡇⠀⠀
```
```
[1] (Chat Commands)
[2] (Troll Commands)
[3] (Group Chat Commands)
[4] (Other Menu Commands)
[5] (Fun Commands)
[6] (Raid Commands)
[7] (Utility Commands)
[8] (NSFW Commands)
[9] (Auto Commands)
[10] (Profile Commands)
[11] (VC Commands) - coming soon this shit taking long
```
```
Choose : {PREFIX}1 - 10
```
```
"Justice is a fucking pedophile-land fucking skids"
```
""")
@bot.command(name="1")
async def social1(ctx):
    await ctx.send(f"""
```
[CHAT] 
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}autoreact <user> <emoji> - auto react
[2] {PREFIX}autoreactend - Stop auto react
[3] {PREFIX}execute <user> - Execute that retard [in gc only]
[4] {PREFIX}exend - Stop execute
[5] {PREFIX}autopin <user> - Auto Pin
[6] {PREFIX}autopinend - Stop Auto Pin
[7] {PREFIX}murder <user> - Murder that Nigga
[8] {PREFIX}outlast <user> - Outlast
[9] {PREFIX}oend - Stop Outlast
[10] {PREFIX}pressure <user> - Auto pressure OP
[11] {PREFIX}pend - Stop Auto pressure
[12] {PREFIX}autokill <user> - Auto kill that retard [custom auto responder]
[13] {PREFIX}autokill stop - Stop AK
[14] {PREFIX}autokill add <message> - Add Messages for AK
[15] {PREFIX}autokill remove <message> - Remove AK Message
[16] {PREFIX}autokill list - AK Messages List
[17] {PREFIX}stfu <user> - Auto deletes user's message
[18] {PREFIX}stfuoff - stop ADLE
[19] {PREFIX}flood <user> - flood execute
[20] {PREFIX}fend <user> - stop flood
[21] {PREFIX}ladder <user> - Ladder execute
[22] {PREFIX}lend - stop ladder
[23] {PREFIX}altreact <user> <emojis> = alternate react
[24] {PREFIX}altreactend - stop alt react
```
""")
@bot.command(name="2")
async def social2(ctx):
    await ctx.send(f"""
```
[TROLL]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}retard <user> - Retard check
[2] {PREFIX}swat <user> - SWAT user
[3] {PREFIX}skid <user> - Skid check
[4] {PREFIX}edater <user> - Edate check
[5] {PREFIX}pedo <user> - Pedo check
[6] {PREFIX}rape <user> - Rape
[7] {PREFIX}date <user> - Date someone
[8] {PREFIX}diddy <user> - Diddy check aka baby fucker
[9] {PREFIX}smelly <user> - Smell check
[10] {PREFIX}faggot <user> - Faggot check
[11] {PREFIX}cringe <user> - Cringe check
[12] {PREFIX}hindu <user> - hindu check
[13] {PREFIX}relationship <user> - relationship check  
[14] {PREFIX}dripcheck <user> - drip check
[15] {PREFIX}discordreport <user> - discord report
[16] {PREFIX}stats <user> - check stats
[17] {PREFIX}ceepeelover <user> - ceepee lover check
[18] {PREFIX}godly <user> - godly check
[19] {PREFIX}GOAT <user> - goat check
[20] {PREFIX}nitro - send nitro not a real nitro u poor faggot
[21] {PREFIX}cum <user> - cum on user LMAOOOOOO
[22] {PREFIX}fuckmom <user> - rape user's Mom
[23] {PREFIX}aura <user> - aura check
[24] {PREFIX}spit <user> - spit on user
[25] {PREFIX}stomp <user> - stomp on user
[26] {PREFIX}sigma <user> - sigma check
```
""")
@bot.command(name="3")
async def social3(ctx):
    await ctx.send(f"""
```
[GROUP CHAT]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}gc - Group name spammer
[2] {PREFIX}gcend - Stop Gc spammer
[3] {PREFIX}gclock <on/off> - Gc Locker
[4] {PREFIX}ugc <user> - gc name spammer + user mention
[5] {PREFIX}ugcend - stop UGC
```
""")
@bot.command(name="4")
async def social4(ctx):
    await ctx.send(f"""
```
[OTHER MENU]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}g - GC menu
[2] {PREFIX}autopress - Auto pressure menu
[3] {PREFIX}nuke - Nuke Menu
```
""")
@bot.command(name="5")
async def social5(ctx):
    await ctx.send(f"""
```
[FUN]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}kiss <user> - kiss someone <3
[2] {PREFIX}slap <user> - slap someone
[3] {PREFIX}wave <user> - wave at someone
[4] {PREFIX}hug <user> - hug someone
[5] {PREFIX}cuddle <user> - cuddle someone <3
[6] {PREFIX}hurt <user> - hurt someone
[7] {PREFIX}bite <user> - bite someone
[8] {PREFIX}poke <user> - poke someone
[9] {PREFIX}cry - cry ;-;
[10] {PREFIX}smile - smile :D
[11] {PREFIX}sleep - zzzzzzzzzz
[12] {PREFIX}smug <user> - smug someone
[13] {PREFIX}handhold <user> - hold someone hand
[14] {PREFIX}highfive <user> - high-five with someone
[15] {PREFIX}dance - dance 
[16] {PREFIX}blush - blush UWU
[17] {PREFIX}wink - wink ;)
[18] {PREFIX}yeet <user> - yeet someone
[19] {PREFIX}nom <user> - ate someone
[20] {PREFIX}lick <user> -  lick someone
[21] {PREFIX}bully <user> - bully someone
```
""")
@bot.command(name="6")
async def social6(ctx):
    await ctx.send(f"""
```
[RAID]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}spamthread - Spam Threads
[2] {PREFIX}raid - Raid in a server no admin
[3] {PREFIX}lagcord - crash mobile users
[4] {PREFIX}pollraid <amount> - Poll raider
[5] {PREFIX}clschat - clear chat
[6] {PREFIX}karma - nuke server
[7] {PREFIX}ctc - Create 50 channels
[8] {PREFIX}cvc - Create 50 VC
[9] {PREFIX}spam <amount> <message> - spammer 
```
""")
@bot.command(name="7")
async def social7(ctx):
    await ctx.send(f"""
```
[UTILITY]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}autobump - Auto bump on disboard
[2] {PREFIX}autobumpend Stop Auto bump
[3] {PREFIX}ping - check ms
[4] {PREFIX}uptime - uptime
```
""")
@bot.command(name="8")
async def social8(ctx):
    await ctx.send(f"""
```
[NSFW 18+]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}ecchi <user> - <3
[2] {PREFIX}hentai <user> - <3
[3] {PREFIX}uniform <user> - <3
[4] {PREFIX}maid <user> - <3
[5] {PREFIX}oppai <user> - <3
[6] {PREFIX}selfies <user> - <3
[7] {PREFIX}raiden <user> - <3
[8] {PREFIX}marin <user> - <3
[9] {PREFIX}4k - <3
[10] {PREFIX}hboobs - <3
[11] {PREFIX}anal - <3
[12] {PREFIX}hanal - <3
[13] {PREFIX}boobs - <3
[14] {PREFIX}gif - <3
```
""")
@bot.command(name="9")
async def social9(ctx):
    await ctx.send(f"""
```
[AUTO PROFILE]
```
""")
    await ctx.send(f"""
```
[1] {PREFIX}rotateguild - Start Auto Tag Changer
[2] {PREFIX}rotateguild stop - Stop Auto Tag Changer
[3] {PREFIX}rotateguild status - Shows Status for Tag changer
[4] {PREFIX}rotateguild delay <delay> - Change Tag Changer Delay 
[5] {PREFIX}autostatus <text1,text2,text3,more> - Auto Status Changer
[6] {PREFIX}autostatusend - Stop auto status changer
[7] {PREFIX}autoemoji <emoji1.emoji2,more> - Auto status Emoji changer
[8] {PREFIX}autoemojiend - stop ATSEMC
[9] {PREFIX}autopronoun <pronoun1,pronoun2,more> - Auto pronoun changer
[10] {PREFIX}autopronounend - stop ATPN
[11] {PREFIX}autobio <bio1,bio2,more> - Auto bio changer
[12] {PREFIX}autobioend - stop ABIO
```
 """)
@bot.command(name="10")
async def social10(ctx):
    await ctx.send(f"""
```
[PROFILE]
```
```
[1] {PREFIX}setbio <bio> - Change bio
[2] {PREFIX}setname <name> - Change Global name
[3] {PREFIX}setpfp <imgurl> - Change pfp
[4] {PREFIX}setpronoun <pronoun> - Change pronoun
```
""")


# wordlist

insults = [
    "SHUT THE FUCKUP", "UR A BITCH", "LOL", "SHUT YO LAME ASS UP NIGGA",
    "DONT FOLD", "DORK ASS CUNT", "FUCK ASS BITCH",
    "SMD HEADASS NIGGA LMFAO UR WORTH NOTHING TO ME", "UR MY BITCH",
    "FUCK ASS NIGGA", "?", "UR MY SEED", "UR A HOE", "NIGGA U DIED TO ME",
    "IM FASTER THEN U SON", "UR A NERD", "🤓", "DONT STEP TO ME AGAIN",
    "NIGGA FOLDED TO ME", "PIPE THE FUCK DOWN", "I OWN U SON", "UR SLOW",
    "UR A BITCH", "LMFAO", "I DONT KNOW U", "FUCK ASS CUNT", "NIGGA TRIED STEPPING",
    "HOW DID U GET HOED LIKE THAT", "DUMB ASS BITCH", "I DONT FOLD",
    "SHUT THE FUCK UP", "TRY STEPPING AGAIN", "UR A BITCH",
    "DUMB ASS NIGGA", "DUMB ASS BITCH THOUGHT HE COULD STEP",
    "DO SUM LMFAO I RULE U", "SIGN UR LIFE AWAY TO XOM", "EW WHOS THIS UGLY RANDOM ON MY REPLYS?",
    "WHY RU DUCKING?", "COME PACK ME UR SLOW", "USING 1 TOK AND STILL FUCKING THIS DORK LMFAOOOOOOOOOOOOOOOOOOOOOOOOOO",
    "THIS POORON CANT DO SHIT", "SHOW ME UR FUNDS", "LOLLL THIS DORK  CANT DO SHIT TO ME",
    "MY EGO BIGGER THAN YO DICK NIGGA", "LMAO ARENT U A PEDO?", "SHOW ME UR HARDRIVE PEDOO", "WHY ARE YOU SO SLOW LMFAOOO",
    "IM CRYING THIS KID IS GETTING RATE LIMTED", "LMFAO DONT SPEAK TO ME U EDATE SON", "LMFAO ILL TRAP U SON",
    "WHY RU FOLDING TO ME LOL", "U CANT CODE U STAND NO CHANCE AGAINST ME CRY", "LMFAO NICE DUCK KID",
    "CARVE MY NAME INTO UR SKIN CMD OWNS ME", "LOL NICE SKID", "BOW DOWN TO ME WHORE", "I OWN U CUCK",
    "BOW DOWN TO ME", "STOP PACKING", "U LOVE SUCKING ON MY DICK", "UGLY FAN", "DONT STEP I OWN THIS",
    "IM UR GOD", "U USE GRABIFY TO DOX LMFAO", "CUT 4 ME SLUT", "UR SLOW", "U CANT DO NOTHING",
    "I OWN U WHORE CMD29", "HANG URSELF JEW", "I DONT FOLD UR MY HOE", "UR PC IS SLOW",
    "NIGGAS DUCKING LMFAO", "L FUCKING PRESS CUTWHORE", "DORKS I OWN THIS CHAT", "WHY IS THIS NIGGA CRYING LOL",
    "U CANT HARM ME",  "STREAM UR DEATH", "ILL RAIL UR BITCH",
    "UR E GIRL CALLS ME DADDY LMFAO UR WORTHLESS", "OH MY GOOD LOOKING WHORE", "KEEP TYPING SO I CAN EXILE U",
    "WHY ARE YOU SO SLOW IM USING 1 ACC LOL", "BITCHLESS NIGGA HAD TO GET HIS E FRIENDS", "UR SAD AND WORTHLESS",
    "U AMOUNT TO NOTHING", "I RULE YOU", "I HOE U", "YOUR LIFE IS WORTHLESS UR PACKS ARE SLOW LOG OUT",
    "THIS NEVER STOPS", "gayest shit i seen all year", "THIS KID IS OWNED", "WHY CANT U FIGHT BACK",
    "CMD29 OWNS YOU CUCK", "FUCK ASS DORK U CANT DO SHIT", "WHO THIS BITCH THINK HE IS", "WHY ARE YOU DUCKING?",
    "COME CRY TO DADDY", "NIGGAS CANT DO SHIT", "ACCEPT UR FATE", "I KILLED U", "NICE RUN",
    "KID CANT DO SHIT HES CRYING",  "IMA BEAM U", "STOP REPPING UR SHITTY CLAN",
    "WHY ARE YOU SO UNKNOWN", "COME DO SOMETHING", "OD ON PAINKILLERS",
    "WHY ARE U SO SHITTY", "UR POOR AND CANT DO SHIT", "COME DO SOMETHING", "I RUN THIS SHIT",
    "YOU'RE A FAILURE", "STAY SILENT, I OWN YOU", "DON'T PACK ME AGAIN", 
    "YOU'RE DONE", "KEEP TALKING JR", "MY MOM TYPES FASTER THAN THIS WHAT THE FUCK LMFAOO", 
    "YO FATASS CANT TYPE", "UR MY HOE", 
    "YOU'RE THE SLUT OF THIS SERVER", "YOU'RE PATHETIC", 
    "YOU'LL NEVER BE GOOD ENOUGH", "KEEP CRYING", "I'LL TAKE EVERYTHING FROM YOU",
    "YOU'RE EMBARRASSING YOURSELF", "YOUR BEST IS STILL TRASH", "BOW DOWN AND ACCEPT DEFEAT",
    "YOU'RE A NOBODY",  "SIT DOWN AND SHUT UP",
    "EVERYONE'S TIRED OF YOUR BS", "I'M YOUR GOD CUCK", "YOU ALR LOST LMFAOP",
    "NOTHING YOU DO WILL WORK", "KEEP HIDING BEHIND YOUR SCREEN", "YOUR LIFE'S A JOKE",
    "I'M UR OWNER, YOU'RE ASS", "SAY SOMETHING",
    "COME CHALLENGE ME", "YOUR WHOLE EXISTENCE IS TO SERVE ME","HOW ARE YOU USING A SKIDDED CLIENT AND STILL SLOW WTF 😂 "
]


bane = [
    "SHUT THE FUCKUP", "UR A BITCH", "LOL", "SHUT YO LAME ASS UP NIGGA",
    "DONT FOLD", "DORK ASS CUNT", "FUCK ASS BITCH",
    "SMD HEADASS NIGGA LMFAO UR WORTH NOTHING TO ME", "UR MY BITCH",
    "FUCK ASS NIGGA", "?", "UR MY SEED", "UR A HOE", "NIGGA U DIED TO ME",
    "IM FASTER THEN U SON", "UR A NERD", "🤓", "DONT STEP TO ME AGAIN",
    "NIGGA FOLDED TO ME", "PIPE THE FUCK DOWN", "I OWN U SON", "UR SLOW",
    "UR A BITCH", "LMFAO", "I DONT KNOW U", "FUCK ASS CUNT", "NIGGA TRIED STEPPING",
    "HOW DID U GET HOED LIKE THAT", "DUMB ASS BITCH", "I DONT FOLD",
    "SHUT THE FUCK UP", "TRY STEPPING AGAIN", "UR A BITCH",
    "DUMB ASS NIGGA", "DUMB ASS BITCH THOUGHT HE COULD STEP",
    "DO SUM LMFAO I RULE U", "SIGN UR LIFE AWAY TO LAP", "I DONT FOLD ILL GO FOREVER",
    "WHY RU DUCKING?", "UR NOT FAST COME AUTO AND STILL DIE", "ONE CLIENT CAN STILL CUCK U",
    "THIS POORON CANT DO SHIT", "1 2 3 4 5 6 7 8 9 10 LMFAO U FUCKING DIED", "SHOW ME UR FUNDS", "LOLLL THIS DORK  CANT DO SHIT TO ME",
    "MY EGO BIGGER THAN YO DICK NIGGA", "LMAO ARENT U A PEDO?", "SHOW ME UR HARDRIVE PEDOO", "WHY ARE YOU SO FAT LOOL",
    "KID IS GETTING RATE LIMTED", "LMFAO DONT SPEAK TO ME U EDATE SON", "LMFAO ILL TRAP U SON",
    "WHY RU FOLDING TO ME LOL", " U STAND NO CHANCE AGAINST ME CRY", "LMFAO NICE DUCK KID", 
    "CARVE MY NAME INTO UR SKIN", "LOL NICE FOLD", "BOW DOWN TO ME WHORE", "I OWN U CUCK", 
    "BOW DOWN TO ME", "STOP PACKING", "U LOVE SUCKING ON MY DICK", "UGLY FAN", "DONT STEP I OWN THIS",
    "IM UR GOD", "U USE GRABIFY TO DOX LMFAO", "CUT 4 ME SLUT", "UR SLOW", "U CANT DO NOTHING",
    "I OWN U WHORE", "HANG URSELF JEW", "I DONT FOLD UR MY HOE", "I NEVER FOLD OR DIE ILL MAKE YOU BLEED I RUN YOU",
    "NIGGAS DUCKING LMFAO", "L FUCKING PRESS ", "DORK ASS NIGGA", "WHY IS THIS NIGGA CRYING LOL",
    "U CANT HARM ME", "YOUS A BITCH LOL KILL URSELF", "STREAM UR DEATH", "ILL RAIL UR BITCH",
    "UR E GIRL DONT FW U ", "U FINGER URSELF", "KEEP TYPING SO I CAN EXILE U", 
    "WHY ARE YOU SO SLOW IM USING 1 ACC LOL", "BITCHLESS NIGGA HAD TO GET HIS E FRIENDS", "UR SAD AND WORTHLESS",
    "U AMOUNT TO NOTHING", "I RULE YOU", "I HOE U", "YOUR LIFE IS WORTHLESS UR PACKS ARE SLOW LOG OUT",
    "THIS NEVER STOPS", "gayest shit i seen all year", "THIS KID IS OWNED", "WHY CANT U FIGHT BACK",
    "LAP OWNS YOU CUCK", "FUCK ASS DORK U CANT DO SHIT", "WHO THIS BITCH THINK HE IS", "WHY ARE YOU DUCKING?",
    "COME CRY TO DADDY", "NIGGA CANT DO SHIT", "ACCEPT UR FATE", "I KILLED U", "NICE RUN", 
    "KID CANT DO SHIT HES CRYING", "I OWN ALL UR E GIRLS", "IMA BEAM U", "STOP REPPING UR SHITTY CLAN",
    "2779 WAS MORE HARMFUL THAN THIS", "WHY ARE YOU SO UNKNOWN", "COME DO SOMETHING", "OD ON PAINKILLERS",
    "WHY ARE U SO SHITTY", "UR POOR HTML CANT DO SHIT", "COME DO SOMETHING", "I RUN THIS SHIT",
    "YOU'RE A FAILURE", "STAY SILENT, I OWN YOU", "DON'T PACK ME AGAIN", 
    "I HOE YOU UR SHITTY CORD CANT OUTLAST ME I DONT DIE", "KEEP TALKING JR", "MY MOM TYPES FASTER THAN THIS WHAT THE FUCK LMFAOO", 
    "YO FATASS CANT TYPE", "UR MY HOE", "KEEP CRYING", "I'LL TAKE EVERYTHING FROM YOU",
    "YOU'RE EMBARRASSING YOURSELF", "YOUR FUCKING ASS", "BOW DOWN AND ACCEPT DEFEAT",
    "YOU'RE A NOBODY",  "SIT DOWN AND SHUT UP",
    "EVERYONE'S TIRED OF YOUR BS", "I'M YOUR GOD CUCK", "YOU ALR LOST LMFAOP",
    "NOTHING YOU DO WILL WORK", "KEEP HIDING BEHIND YOUR SCREEN", "YOUR LIFE'S A JOKE",
    "I'M UR OWNER, YOU'RE ASS", "SAY SOMETHING",
    "COME CHALLENGE ME", "YOUR WHOLE EXISTENCE IS TO SERVE ME","HOW ARE YOU USING A SKIDDED CLIENT AND STILL SLOW WTF 😂 "
    "SHUT THE FUCKUP", "UR A BITCH", "LOL", "SHUT YO LAME ASS UP NIGGA",
    "DONT FOLD", "DORK ASS CUNT", "FUCK ASS BITCH",
    "SMD HEADASS NIGGA LMFAO UR WORTH NOTHING TO ME", "UR MY BITCH",
    "FUCK ASS NIGGA", "?", "UR MY SEED", "UR A HOE", "NIGGA U DIED TO ME",
    "IM FASTER THEN U SON", "UR A NERD", "🤓", "DONT STEP TO ME AGAIN",
    "NIGGA FOLDED TO ME", "PIPE THE FUCK DOWN", "I OWN U SON", "UR SLOW",
    "UR A BITCH", "LMFAO", "I DONT KNOW U", "FUCK ASS CUNT", "NIGGA TRIED STEPPING",
    "HOW DID U GET HOED LIKE THAT", "DUMB ASS BITCH", "I DONT FOLD",
    "SHUT THE FUCK UP", "TRY STEPPING AGAIN", "UR A BITCH",
    "DUMB ASS NIGGA", "DUMB ASS BITCH THOUGHT HE COULD STEP",
    "OUT LAST ME I NEVER DIE", "COME DIE TO ME NIGGA", 
]


#cmds
self_gcname = [
    "your a loser",
    "yo faggot wake up",
    "yo {user} your my bitch",
    "idk you loser",
    "{user} come meet god for me",
    "ill pound your head in",
    "ill make you look unreconizable"
]

@bot.command()
async def ugc(ctx, user: discord.User):
    global ugc_task, unused_names

    if ugc_task is not None and not ugc_task.done():
        await ctx.send("```Group chat name changer is already running```")
        return

    if not isinstance(ctx.channel, discord.GroupChannel):
        await ctx.send("```This command can only be used in group chats```")
        return

    unused_names = list(self_gcname)

    async def name_changer():
        counter = 1
        while True:
            try:
                if not unused_names:
                    unused_names.extend(self_gcname)
                base_name = random.choice(unused_names)
                unused_names.remove(base_name)

                formatted = base_name.replace("{user}", user.name).replace("{UPuser}", user.name.upper())
                new_name = f"{formatted} {counter}"

                await ctx.channel._state.http.request(
                    discord.http.Route(
                        'PATCH',
                        '/channels/{channel_id}',
                        channel_id=ctx.channel.id
                    ),
                    json={'name': new_name}
                )

                counter += 1
                await asyncio.sleep(0.1)

            except discord.HTTPException as e:
                if e.code == 429:
                    retry_after = getattr(e, 'retry_after', 5)
                    await asyncio.sleep(retry_after)
                    continue
                await ctx.send(f"```HTTP Error: {e}```")
                break
            except asyncio.CancelledError:
                break
            except Exception as e:
                await ctx.send(f"```Unexpected Error: {e}```")
                break

    ugc_task = asyncio.create_task(name_changer())
    await ctx.send("```Group chat name changer started```")

@bot.command()
async def ugcend(ctx):
    global ugc_task
    
    if ugc_task is None:
        await ctx.send("```Group chat name changer is not currently running```")
        return
        
    ugc_task.cancel()
    ugc_task = None
    await ctx.send("```Group chat name changer stopped```")


@bot.command()
async def spit(ctx, user: discord.User):
    try:
        if user:
            await ctx.message.delete()
            await spit_user(ctx.channel, user)
        else:
            await ctx.send("User not found.")
    except Exception as e:
        await ctx.send(f"An error occurred: {e}")

async def spit_user(channel, user):
    try:
        await channel.send(f"Let me spit on this cuck named {user.mention} 💦")
        await asyncio.sleep(1)
        await channel.send(f"*Spits on* {user.mention} 💦")
        await asyncio.sleep(1)
        await channel.send(f"Fuck up you little slut {user.mention} 💦")
        await asyncio.sleep(1)
        await channel.send(f"*Spits on again and* {user.mention} *again* 💦")
        await asyncio.sleep(1)
        await channel.send(f"Smelly retard got spat on now suck it u fucking loser {user.mention} 💦")
    except Exception as e:
        await channel.send(f"An error occurred: {e}")

@bot.command()
async def stomp(ctx, user: discord.User):
    try:
        if user:
            await ctx.message.delete()
            await stomp_user(ctx.channel, user)
        else:
            await ctx.send("User not found.")
    except Exception as e:
        await ctx.send(f"An error occurred: {e}")

async def stomp_user(channel, user):
    try:
        await channel.send(f"Lemme stomp on this nigga named {user.mention} LMFAO")
        await asyncio.sleep(1)
        await channel.send(f"*Stomps on* U tran fuck LMFAO {user.mention} :foot: ")
        await asyncio.sleep(1)
        await channel.send(f"come get stomped on again {user.mention}... :smiling_imp: ")
        await asyncio.sleep(1)
        await channel.send(f"*Stomps on again* {user.mention}... :smiling_imp: ")
        await asyncio.sleep(1)
        await channel.send(f"ur my whore bitch {user.mention}... :smiling_imp: ")
        await asyncio.sleep(1)
        await channel.send(f"*Stomped on once again* {user.mention}... :smiling_imp:")
    except Exception as e:
        await channel.send(f"An error occurred: {e}")

@bot.command()
async def sigma(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% sigma")

@bot.command(name='ladder')
async def ldr(ctx, user: discord.User = None):
    global ldr_task


    target = user


    await ctx.message.delete()




    async def send_messages():
        while True:
            try:
                
                random.shuffle(bane)

                
                for line in bane:
                   
                    formatted_message = '\n'.join([f"# {word}" for word in line.split()]) + f"\n{target.mention}\n ```DONT FOLD```"

                    
                    if isinstance(ctx.channel, discord.DMChannel): 
                        await ctx.author.send(formatted_message)
                    else:  # Group Chats and Servers
                        await ctx.send(formatted_message)

                    
                    await asyncio.sleep(0.1)

               
                random.shuffle(bane)  

            except asyncio.CancelledError:
                
                print("Task has been canceled.")
                break
            except Exception as e:
                
                print(f"An error occurred: {e}")
                await asyncio.sleep(1)  


    ldr_task = bot.loop.create_task(send_messages())



@bot.command(name='lend')
async def stop_ldr(ctx):
    global ldr_task

    if ldr_task and not ldr_task.done():

        ldr_task.cancel()
        await ctx.send("```ladder has been stoped```")
    else:
        await ctx.send("```ladderend havent been active```")


pronoun_rotation_task = None
channel_rotation_task = None
@bot.command()
async def autopronoun(ctx, *pronouns):
    global pronoun_rotation_task

    if pronoun_rotation_task and pronoun_rotation_task.is_running():
        pronoun_rotation_task.cancel()
        await ctx.send("```Stopped previous pronoun rotation.```")

    if not pronouns:
        await ctx.send("```Please provide at least two pronouns to rotate.```")
        return

    pronoun_rotation_task = PronounRotationTask(ctx, pronouns)
    pronoun_rotation_task.start()
    await ctx.send(f"```Started rotating pronouns: {', '.join(pronouns)}```")

@bot.command()
async def autopronounend(ctx):
    global pronoun_rotation_task

    if pronoun_rotation_task and pronoun_rotation_task.is_running():
        pronoun_rotation_task.cancel()
        await ctx.send("```Stopped rotating pronouns.```")
    else:
        await ctx.send("```No pronoun rotation task running.```")

class PronounRotationTask:
    def __init__(self, ctx, pronouns):
        self.ctx = ctx
        self.pronouns = pronouns
        self.index = 0

    def start(self):
        self.task = asyncio.create_task(self.rotate_pronouns())

    def cancel(self):
        self.task.cancel()

    def is_running(self):
        return not self.task.done()

    async def rotate_pronouns(self):
        headers = {
            "Authorization": bot.http.token,
            "Content-Type": "application/json"
        }
        url_api_info = "https://discord.com/api/v9/users/%40me/profile"

        while True:
            try:
                current_pronoun = self.pronouns[self.index]
                self.index = (self.index + 1) % len(self.pronouns)

                response = requests.patch(url_api_info, headers=headers, json={"pronouns": current_pronoun})

                if response.status_code == 200:
                    print(f"Pronoun updated to: {current_pronoun}")
                else:
                    print(f"Failed to update pronoun: {response.status_code} - {response.json()}")
                    break

                await asyncio.sleep(8)

            except Exception as e:
                await self.ctx.send(f"```An error occurred: {e}```")
                break


rotate_bio_task = None
bio_phrases = []
bio_index = 0

@bot.command()
async def autobio(ctx, *phrases):
    global rotate_bio_task, bio_phrases, bio_index

    if not phrases:
        await ctx.send("```Usage: $autobio <text1> <text2> <text3> ...```")
        return

    bio_phrases = phrases
    bio_index = 0

    if rotate_bio_task and not rotate_bio_task.done():
        rotate_bio_task.cancel()

    rotate_bio_task = asyncio.create_task(bio_rotator())
    await ctx.send("```Started rotating bio.```")

async def bio_rotator():
    global bio_index

    headers = {
        "Content-Type": "application/json",
        "Authorization": bot.http.token
    }
    url_api_info = "https://discord.com/api/v9/users/%40me/profile"

    while bio_phrases:
        new_bio = {"bio": bio_phrases[bio_index]}

        try:
            response = requests.patch(url_api_info, headers=headers, json=new_bio)
            if response.status_code == 200:
                print(f"Bio updated to: {bio_phrases[bio_index]}")
            else:
                print(f"Failed to update bio: {response.status_code} - {response.json()}")

            bio_index = (bio_index + 1) % len(bio_phrases)

        except Exception as e:
            print(f"An error occurred: {e}")
            return
        await asyncio.sleep(8)

@bot.command()
async def autobioend(ctx):
    global rotate_bio_task

    if rotate_bio_task and not rotate_bio_task.done():
        rotate_bio_task.cancel()
        rotate_bio_task = None
        await ctx.send("```Stopped rotating bio.```")
    else:
        await ctx.send("```No bio rotation task is running.```")

@bot.command()
async def aura(ctx, user: discord.User):
        await ctx.message.delete()
        aura_value = random.randint(1, 1000000)
        await ctx.send(f"{user.mention} has {aura_value} aura!")

@bot.command()
async def fuckmom(ctx, user: discord.User):
    try:
        if user:
            await ctx.message.delete()
            await bangmom_user(ctx.channel, user)
        else:
            await ctx.send("User not found.")
    except Exception as e:
        await ctx.send(f"An error occurred: {e}")

async def bangmom_user(channel, user):
    try:
        await channel.send(f"LOL IM FUCKING {user.mention}'S MOTHER LOL HER PUSSY IS AMAZING")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} HER PUSSY IS SO GOOD OH MYY")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **I SMACKED THE SHIT OUT OF HER ASS** 😈")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **MADE HER PUSSY SLOPPY**")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **GET SAD I DONT CARE BITCH*")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **FUCKIN HELL SHE LASTED A LONG TIME**")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **IM UR STEP-DAD NOW CALL ME DADDY FUCK**")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **IM UR GOD**")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **UR MY SLAVE NOW**")
        await asyncio.sleep(0.1)
        await channel.send(f"{user.mention} **SHITTY FUCK LOL**")
    except Exception as e:
        await channel.send(f"An error occurred: {e}")

@bot.command()
async def cum(ctx, user: discord.User):
        await ctx.message.delete()
        await ctx.send(f"# yo slut {user.mention}, i cummed on u OLOLOLOL")

@bot.command()
async def GOAT(ctx, user: discord.User):
    percentage = random.randint(10000, 100000)
    await ctx.send(f"{user.mention} is {percentage}% GOAT, ayy dis nigga is a goat\n W LOLOLOLO")


@bot.command()
async def ceepeelover(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% ceepee, nigga ew a pedophile\n nigga idols are chiefjustice and mourn lolololo ☠️")


@bot.command()
async def nitro(ctx, user: discord.User):
    await ctx.send(f"{user.mention} https://media.discordapp.net/attachments/1153645269745926174/1194096579011956767/ezgif-1-c9599ca267.gif?ex=674bc199&is=674a7019&hm=9a1af4657b58be730316c368c9c2a206f8695f3d05a0c0e892a96399dccf42b4&=&width=292&height=198\n yes ur not getting nitro fuck ass nigga")    


@bot.command()
async def godly(ctx, user: discord.User):
    percentage = random.randint(1,150)
    await ctx.send(f"{user.mention} is {percentage}% godly\n nigga is not godly LOLOLO nigga is a fuckin lowtier")
    

@bot.command()
async def stfu(ctx, user: discord.User):
    if member.id not in autodele_users:
        autodele_users[member.id] = True
        await ctx.send(f"shut the fuck up faggot {member.mention} ur message is being auto deleted OLOL")
    else:
        await ctx.send(f"{member.mention} has auto delete on them already")

@bot.command()
async def stfuoff(ctx, user: discord.User):
    if member.id in autodele_users:
        del autodele_users[member.id]
        await ctx.send(f"{member.mention} `auto delete has been turned off`")
    else:
        await ctx.send(f"{member.mention} `doesn't have auto delete on them`")


autodele_users = {}
stfu_users = {}

STAT_RESPONSES = {
    'rizz_levels': ['-9999', '-∞', 'ERROR: NOT FOUND', 'Below Zero', 'Nonexistent', 'Windows 95'],
    'bitches': ['0', '-1', 'Negative', 'None', 'Error 404', 'Imaginary'],
    'grass_status': ['Never Touched', 'What is Grass?', 'Allergic', 'Grass Blocked', 'Touch Pending'],
    'karma_levels': ['-999', '-∞', 'Rock Bottom', 'Below Sea Level', 'Catastrophic'],
    'cringe_levels': ['Maximum', '∞%', 'Over 9000', 'Critical', 'Terminal', 'Beyond Science'],
    'final_ratings': ['MASSIVE L', 'CRITICAL FAILURE', 'TOUCH GRASS ASAP', 'SYSTEM FAILURE', 'FATAL ERROR'],
    

    'time_spent': ['25/8', '24/7/365', 'Unhealthy Amount', 'Too Much', 'Always Online'],
    'nitro_status': ['Begging for Gifted', 'None (Too Broke)', 'Expired', 'Using Fake Nitro'],
    'friend_types': ['All Bots', 'Discord Kittens', 'Fellow Basement Dwellers', 'Alt Accounts'],
    'pfp_types': ['Anime Girl', 'Genshin Character', 'Stolen Art', 'Discord Default'],
    
    'relationship_status': ['Discord Mod', 'Forever Alone', 'Dating Discord Bot', 'Married to Anime'],
    'dating_success': ['404 Not Found', 'Task Failed', 'Loading... (Never)', 'Error: No Data'],
    'red_flags': ['Too Many to Count', 'Infinite', 'Yes', 'All of Them', 'Database Full'],
    'dm_status': ['Left on Read', 'Blocked', 'Message Failed', 'Seen-zoned']
}

@bot.command()
async def stats(ctx, user: discord.User):
    loading = await ctx.send(f"```Loading stats for {user.name}...```")
    
    stats = f"""STATS FOR {user.name}:
    
Rizz Level: {choice(STAT_RESPONSES['rizz_levels'])}
Bitches: {choice(STAT_RESPONSES['bitches'])}
Grass Touched: {choice(STAT_RESPONSES['grass_status'])}
Discord Karma: {choice(STAT_RESPONSES['karma_levels'])}
Touch Grass Rating: {randint(0, 2)}/10
Cringe Level: {choice(STAT_RESPONSES['cringe_levels'])}
L's Taken: {randint(999, 9999)}+
W's Taken: {randint(-1, 0)}
    
FINAL RATING: {choice(STAT_RESPONSES['final_ratings'])}"""
    
    await asyncio.sleep(2)
    await loading.edit(content=f"```{stats}```")

@bot.command()
async def discordreport(ctx, user: discord.User):
    loading = await ctx.send(f"```Generating Discord report card for {user.name}...```")
    
    report = f"""DISCORD REPORT CARD FOR {user.name}:

Time Spent: {choice(STAT_RESPONSES['time_spent'])}
Grass Touched: {choice(STAT_RESPONSES['grass_status'])}
Discord Nitro: {choice(STAT_RESPONSES['nitro_status'])}
Server Count: {randint(100, 999)}
DMs: {choice(['Empty', 'All Blocked', 'Only Bots', 'Bot Spam'])}
Friends: {choice(STAT_RESPONSES['friend_types'])}
Profile Picture: {choice(STAT_RESPONSES['pfp_types'])}
Custom Status: {choice(['Cringe', 'Bot Generated', 'Anime Quote', 'Discord Kitten'])}
    
FINAL GRADE: F{'-' * randint(1, 5)}
NOTE: {choice(['Parents Disowned', 'Touch Grass Immediately', 'Seek Help', 'Grass is Green'])}"""
    
    await asyncio.sleep(2)
    await loading.edit(content=f"```{report}```")

@bot.command()
async def relationship(ctx, user: discord.User):
    loading = await ctx.send(f"```Analyzing {user.name}'s relationship stats...```")
    
    report = f"""RELATIONSHIP REPORT FOR {user.name}:

Relationship Status: {choice(STAT_RESPONSES['relationship_status'])}
Dating Success: {choice(STAT_RESPONSES['dating_success'])}
Rizz Level: {choice(STAT_RESPONSES['rizz_levels'])}
Red Flags: {choice(STAT_RESPONSES['red_flags'])}
DM Success Rate: {choice(STAT_RESPONSES['dm_status'])}
Dating Pool: {choice(['Discord Kittens', 'Discord Mods', 'Body Pillows', 'AI Chatbots'])}
Last Date: {choice(['Never', 'In Dreams', 'With AI', 'Error 404'])}
    
FINAL RATING: {choice(['MAIDENLESS', 'CRITICALLY SINGLE', 'TOUCH GRASS REQUIRED', 'RELATIONSHIP.EXE NOT FOUND'])}
SUGGESTION: {choice(['DELETE DISCORD', 'GRASS NEEDS TOUCHING', 'SEEK THERAPY', 'RESTART LIFE'])}"""
    
    await asyncio.sleep(2)
    await loading.edit(content=f"```{report}```")


@bot.command()
async def dripcheck(ctx, user: discord.User):
    loading = await ctx.send(f"```Analyzing {user.name}'s drip...```")
    
    UNSPLASH_ACCESS_KEY = "KOKZn5RF1jHrAUyaj3Q5c2FaKFpGCv5iaZhACmFnWLs"
    search_terms = ["bad fashion", "worst outfit", "terrible clothes", "weird clothing"]
    
    try:
        async with aiohttp.ClientSession() as session:
            search_term = random.choice(search_terms)
            url = f"https://api.unsplash.com/photos/random?query={search_term}&client_id={UNSPLASH_ACCESS_KEY}"
            
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    image_url = data['urls']['regular']
                    
                    report = f"""DRIP INSPECTION FOR {user.name}:

Drip Level: Sahara Desert
Style Rating: Windows 95
Outfit Score: Walmart Clearance
Swag Meter: Empty
Freshness: Expired
Trend Rating: Internet Explorer
Fashion Sense: Colorblind
    
DRIP STATUS: CRITICALLY DRY
RECOMMENDATION: FACTORY RESET

Actual Fit Reference: 👇"""
                    
                    await loading.edit(content=f"```{report}```")
                    await ctx.send(image_url)
                else:
                    await loading.edit(content=f"```{report}```")
    except Exception as e:
        print(f"Error fetching image: {e}")
        await loading.edit(content=f"```{report}```")

@bot.group(invoke_without_command=True)
async def autokill(ctx, user: discord.User = None):
    if ctx.invoked_subcommand is None:
        if not user:
            await ctx.send("```Please mention a user```")
            return
            
        user_id = str(ctx.author.id)
        if user_id not in autokill_messages or not autokill_messages[user_id]:
            await ctx.send("```No messages configured. Use $autokill add <message> to add messages```")
            return
            
        autokill_status[ctx.author.id] = {
            'running': True,
            'target': user
        }
        
        used_messages = set()
        messages_sent = 0
        
        print(f"\n=== Starting Autokill Command ===")
        print(f"Target User: {user.name}")
        
        async def send_message_group(channel):
            nonlocal used_messages, messages_sent
            
            available_messages = [msg for msg in autokill_messages[user_id] if msg not in used_messages]
            if not available_messages:
                used_messages.clear()
                available_messages = autokill_messages[user_id]
                print("\n=== Refreshing message list ===\n")
            
            message = random.choice(available_messages)
            used_messages.add(message)
            
            try:
                full_message = f"{user.mention} {message.replace('{username}', user.display_name)}"
                await channel.send(full_message)
                messages_sent += 1
                print(f"Message sent ({messages_sent}): {message}")
                
            except Exception as e:
                print(f"\nError sending message: {str(e)}")
        
        try:
            while (ctx.author.id in autokill_status and 
                autokill_status[ctx.author.id]['running']):
                
                available_channels = []
                
                for channel in ctx.guild.text_channels:
                    if channel.permissions_for(ctx.guild.me).send_messages:
                        available_channels.append(channel)
                
                if available_channels:
                    random.shuffle(available_channels)
                    
                    for channel in available_channels:
                        await send_message_group(channel)
                        await asyncio.sleep(random.uniform(1.5, 3.5))
                    
                    await asyncio.sleep(random.uniform(5, 10))
                
        finally:
            if ctx.author.id in autokill_status:
                autokill_status[ctx.author.id]['running'] = False
                del autokill_status[ctx.author.id]
        
        print("\n=== Autokill Stopped ===\n")

@autokill.command(name="add")
async def add_kill_message(ctx, *, message: str):
    user_id = str(ctx.author.id)
    if user_id not in autokill_messages:
        autokill_messages[user_id] = []
    
    autokill_messages[user_id].append(message)
    await ctx.send(f"```Added message: {message}```")
    save_kill_messages()

@autokill.command(name="remove")
async def remove_kill_message(ctx, index: int):
    user_id = str(ctx.author.id)
    if user_id not in autokill_messages or not autokill_messages[user_id]:
        await ctx.send("```No messages configured```")
        return
        
    if 1 <= index <= len(autokill_messages[user_id]):
        removed = autokill_messages[user_id].pop(index-1)
        await ctx.send(f"```Removed message: {removed}```")
        save_kill_messages()
    else:
        await ctx.send(f"```Invalid index. Use .autokill list to see message indices```")

@autokill.command(name="list")
async def list_kill_messages(ctx):
    user_id = str(ctx.author.id)
    if user_id not in autokill_messages or not autokill_messages[user_id]:
        await ctx.send("```No messages configured```")
        return
        
    message_list = "\n".join(f"{i+1}. {msg}" for i, msg in enumerate(autokill_messages[user_id]))
    await ctx.send(f"```Your configured messages:\n\n{message_list}```")

@autokill.command(name="clear")
async def clear_kill_messages(ctx):
    user_id = str(ctx.author.id)
    if user_id in autokill_messages:
        autokill_messages[user_id] = []
        await ctx.send("```Cleared all messages```")
        save_kill_messages()
    else:
        await ctx.send("```No messages configured```")

@autokill.command(name="stop")
async def stop_autokill(ctx):
    if ctx.author.id in autokill_status:
        autokill_status[ctx.author.id]['running'] = False
        del autokill_status[ctx.author.id]
        await ctx.send("```Stopped autokill```")
    else:
        await ctx.send("```Autokill is not running```")

def save_kill_messages():
    with open('autokill_config.json', 'w') as f:
        json.dump(autokill_messages, f)

def load_kill_messages():
    global autokill_messages
    try:
        with open('autokill_config.json', 'r') as f:
            autokill_messages = json.load(f)
    except FileNotFoundError:
        autokill_messages = {}

status_rotation_active = False
emoji_rotation_active = False
current_status = ""
current_emoji = ""

@bot.command(name='autostatus')
async def rotate_status(ctx, *, statuses: str):
    global status_rotation_active, current_status, current_emoji
    await ctx.message.delete()
    
    status_list = [s.strip() for s in statuses.split(',')]
    
    if not status_list:
        await ctx.send("```Please separate statuses by commas.```", delete_after=3)
        return
    
    current_index = 0
    status_rotation_active = True
    
    async def update_status_emoji():
        json_data = {
            'custom_status': {
                'text': current_status,
                'emoji_name': current_emoji
            }
        }

        custom_emoji_match = re.match(r'<a?:(\w+):(\d+)>', current_emoji)
        if custom_emoji_match:
            name, emoji_id = custom_emoji_match.groups()
            json_data['custom_status']['emoji_name'] = name
            json_data['custom_status']['emoji_id'] = emoji_id
        else:
            json_data['custom_status']['emoji_name'] = current_emoji

        async with aiohttp.ClientSession() as session:
            try:
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={'Authorization': bot.http.token, 'Content-Type': 'application/json'},
                    json=json_data
                ) as resp:
                    await resp.read()
            finally:
                await session.close()

    await ctx.send(f"```Status rotation started```")
    
    try:
        while status_rotation_active:
            current_status = status_list[current_index]
            await update_status_emoji()
            await asyncio.sleep(2)
            current_index = (current_index + 1) % len(status_list)
                
    finally:
        current_status = ""
        await update_status_emoji()
        status_rotation_active = False

@bot.command(name='autoemoji')
async def rotate_emoji(ctx, *, emojis: str):
    global emoji_rotation_active, current_emoji, status_rotation_active
    await ctx.message.delete()
    

    emoji_list = emojis.split()
    
    if not emoji_list:
        await ctx.send("```Please provide emojis separated by spaces.```", delete_after=3)
        return
    
    current_index = 0
    emoji_rotation_active = True
    
    async def update_status_emoji():
        json_data = {
            'custom_status': {
                'text': current_status,
                'emoji_name': current_emoji
            }
        }
        
        custom_emoji_match = re.match(r'<a?:(\w+):(\d+)>', current_emoji)
        if custom_emoji_match:
            name, emoji_id = custom_emoji_match.groups()
            json_data['custom_status']['emoji_name'] = name
            json_data['custom_status']['emoji_id'] = emoji_id
        else:
            json_data['custom_status']['emoji_name'] = current_emoji

        async with aiohttp.ClientSession() as session:
            try:
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={'Authorization': bot.http.token, 'Content-Type': 'application/json'},
                    json=json_data
                ) as resp:
                    await resp.read()
            finally:
                await session.close()

    await ctx.send(f"```Emoji rotation started```")
    
    try:
        while emoji_rotation_active:
            current_emoji = emoji_list[current_index]
            await update_status_emoji()
            await asyncio.sleep(8)
            current_index = (current_index + 1) % len(emoji_list)
                
    finally:
        current_emoji = ""
        await update_status_emoji()
        emoji_rotation_active = False

@bot.command(name='autostatusend')
async def stop_rotate_status(ctx):
    global status_rotation_active
    status_rotation_active = False
    await ctx.send("```Status rotation stopped.```", delete_after=3)

@bot.command(name='autoemojiend')
async def stop_rotate_emoji(ctx):
    global emoji_rotation_active
    emoji_rotation_active = False
    await ctx.send("```Emoji rotation stopped.```", delete_after=3)


url = {}  


guild_rotation_task = None
guild_rotation_delay = 2.0  

@bot.group(invoke_without_command=True)
async def rotateguild(ctx, delay: float = 2.0):
    global guild_rotation_task, guild_rotation_delay
    
    if guild_rotation_task and not guild_rotation_task.cancelled():
        await ctx.send("```tag rotation is already running```")
        return
        
    if delay < 1.0:
        await ctx.send("```tag must be at least 1 second```")
        return
        
    guild_rotation_delay = delay
    
    async def rotate_guilds():
        headers = {
            "authority": "canary.discord.com",
            "accept": "*/*",
            "accept-language": "en-US,en;q=0.9",
            "authorization": bot.http.token,
            "content-type": "application/json",
            "origin": "https://canary.discord.com",
            "referer": "https://canary.discord.com/channels/@me",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "x-super-properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6ImVuLVVTIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MDgzNiwiY2xpZW50X2V2ZW50X3NvdXJjZSI6bnVsbH0="
        }
        
        while True:
            try:
                async with aiohttp.ClientSession() as session:
                    valid_guild_ids = []
                    
                    async with session.get(
                        'https://canary.discord.com/api/v9/users/@me/guilds',
                        headers=headers
                    ) as guild_resp:
                        if guild_resp.status != 200:
                            await ctx.send("```Failed to fetch guilds```")
                            return
                        
                        guilds = await guild_resp.json()
                        
                        for guild in guilds:
                            test_payload = {
                                'identity_guild_id': guild['id'],
                                'identity_enabled': True
                            }
                            
                            async with session.put(
                                'https://canary.discord.com/api/v9/users/@me/clan',
                                headers=headers,
                                json=test_payload
                            ) as test_resp:
                                if test_resp.status == 200:
                                    valid_guild_ids.append(guild['id'])
                        
                        if not valid_guild_ids:
                            await ctx.send("```No guilds with valid clan badges found```")
                            return
                            
                        await ctx.send(f"```Found {len(valid_guild_ids)} guilds```")
                        
                        while True:
                            for guild_id in valid_guild_ids:
                                payload = {
                                    'identity_guild_id': guild_id,
                                    'identity_enabled': True
                                }
                                async with session.put(
                                    'https://canary.discord.com/api/v9/users/@me/clan',
                                    headers=headers,
                                    json=payload
                                ) as put_resp:
                                    if put_resp.status == 200:
                                        await asyncio.sleep(guild_rotation_delay)
                            
            except asyncio.CancelledError:
                raise
            except Exception as e:
                print(f"Error in guild rotation: {e}")
                await asyncio.sleep(5)
    
    guild_rotation_task = asyncio.create_task(rotate_guilds())
    await ctx.send(f"```Started guild rotation (Delay: {delay}s)```")

@rotateguild.command(name="stop")
async def rotateguild_stop(ctx):    
    global guild_rotation_task
    
    if guild_rotation_task and not guild_rotation_task.cancelled():
        guild_rotation_task.cancel()
        guild_rotation_task = None
        await ctx.send("```Stopped clan rotation```")
    else:
        await ctx.send("```Clan rotation is not running```")

@rotateguild.command(name="delay")
async def rotateguild_delay(ctx, delay: float):
    global guild_rotation_delay
    
    if delay < 1.0:
        await ctx.send("```Delay must be at least 1 second```")
        return
        
    guild_rotation_delay = delay
    await ctx.send(f"```Clan rotation delay set to {delay}s```")

@rotateguild.command(name="status")
async def rotateguild_status(ctx):
    status = "running" if (guild_rotation_task and not guild_rotation_task.cancelled()) else "stopped"
    await ctx.send(f"""```
Guild Rotation Status:
• Status: {status}
• Delay: {guild_rotation_delay}s
```""")


@bot.command(name="ecchi")
async def ecchi(ctx, user: discord.User = None):
    
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=ecchi&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares some ecchi```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="hentai")
async def hentai(ctx, user: discord.User = None):
    
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=hentai&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares some hentai```\n[LUNA 🌸sb]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="uniform")
async def uniform(ctx, user: discord.User = None):
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=uniform&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares some uniform content```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="maid")
async def maid(ctx, user: discord.User = None):
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=maid&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares some maid content```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="oppai")
async def oppai(ctx, user: discord.User = None):
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=oppai&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares some oppai content```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="selfies")
async def selfies(ctx, user: discord.User = None):
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=selfies&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares some selfies```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="raiden")
async def raiden(ctx, user: discord.User = None):
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=raiden-shogun&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares Raiden content```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command(name="marin")
async def marin(ctx, user: discord.User = None):
    async with aiohttp.ClientSession() as session:
        async with session.get('https://api.waifu.im/search/?included_tags=marin-kitagawa&is_nsfw=true') as response:
            if response.status == 200:
                data = await response.json()
                image_url = data['images'][0]['url']
                await ctx.send(f"```{ctx.author.display_name} shares Marin content```\n[LUNA 🌸]({image_url})")
            else:
                await ctx.send("```Failed to fetch image, try again later!```")

@bot.command()
async def boobs(ctx):
    await ctx.message.delete()

    response = requests.get("https://nekobot.xyz/api/image?type=boobs")
    json_data = json.loads(response.text)
    url = json_data["message"]

    await ctx.channel.send(url)
    
    


        

@bot.command()
async def hboobs(ctx):
    await ctx.message.delete()

    
    response = requests.get("https://nekobot.xyz/api/image?type=hboobs")
    json_data = json.loads(response.text)
    url = json_data["message"]

    await ctx.channel.send(url)


@bot.command()
async def anal(ctx):
    await ctx.message.delete()

    
    response = requests.get("https://nekobot.xyz/api/image?type=anal")
    json_data = json.loads(response.text)
    url = json_data["message"]

    await ctx.channel.send(url)




@bot.command()
async def hanal(ctx):
    await ctx.message.delete()

    
    response = requests.get("https://nekobot.xyz/api/image?type=hanal")
    json_data = json.loads(response.text)
    url = json_data["message"]

    await ctx.channel.send(url)




@bot.command(name="4k")
async def caughtin4k(ctx):
    await ctx.message.delete()

    
    response = requests.get("https://nekobot.xyz/api/image?type=4k")
    json_data = json.loads(response.text)
    url = json_data["message"]

    await ctx.channel.send(url)

    


@bot.command()
async def gif(ctx):
    await ctx.message.delete()

    
    response = requests.get("https://nekobot.xyz/api/image?type=pgif")
    json_data = json.loads(response.text)
    url = json_data["message"]

    await ctx.channel.send(url)

@bot.command()
async def faggot(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% faggot\n nigga a fuckin faggot LMFAO 🏳️‍🌈")

@bot.command()
async def cringe(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% cringe\n fuckin cringe faggot 🏳️‍🌈")


@bot.command()
async def hindu(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% Hindu\n go drink cow piss")

@bot.command()
async def ping(ctx):
    latency = bot.latency
    await ctx.send(f"```ansi\n{red}ping: {white}{round(latency * 1000)}ms```")

start_time = datetime.datetime.utcnow()


@bot.command()
async def uptime(ctx):
    now = datetime.datetime.utcnow()
    delta = now - start_time
    days, remainder = divmod(int(delta.total_seconds()), 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    await ctx.send(f"""```ansi
{red}
{days} days 

{hours} hours 

{minutes} minutes 

{seconds} second
```""")

@bot.command()
async def afkcheck(ctx, user: discord.User, count: int):
    global afk_checking
    if afk_checking:
        await ctx.send("```ansi\n[31mAFK check is already running!```")
        return

    afk_checking = True
    await ctx.send(f"Talk here kid you have {count} seconds left {user.mention} ```AFK CHECK LOL```")
    await ctx.message.delete()

    for i in range(1, count + 1):
        if not afk_checking:
            await ctx.send("LOL THIS KID DUCKED LOLOLOL")
            return
        await ctx.send(f"{user.mention} | {i} ```dont fold kid```")
        await asyncio.sleep(1.3)  # Adjust delay for spam speed

    afk_checking = False
    await ctx.send(f"NIGGA THIS KID {user.mention} FOLDED TO ME LOLOL")

channels = ''
gmembers = []
grouplock_group = '0'
t_members = ''
reslock = ''
grouplock = False
bump_task = None
@bot.command()
async def autobump(ctx):
    global bump_task
    
    if bump_task is not None:
        await ctx.send("```Auto bump is already running```")
        return
        
    headers = {
        "authority": "discord.com",
        "method": "PATCH",
        "scheme": "https",
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "en-US",
        "authorization": bot.http.token,
        "content-type": "application/json",
        "origin": "https://discord.com",
        "sec-ch-ua": '"Not/A)Brand";v="99", "Brave";v="115", "Chromium";v="115"',
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9020 Chrome/108.0.5359.215 Electron/22.3.26 Safari/537.36",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "X-Debug-Options": "bugReporterEnabled",
        "X-Discord-Locale": "en-US",
        "X-Discord-Timezone": "Asia/Calcutta",
        "X-Super-Properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiRGlzY29yZCBDbGllbnQiLCJyb2xlIjoiRGlzY29yZCBDbGllbnQiLCJyb2xlX2V2ZW50X3NvdXJjZSI6bnVsbH0="
    }

    payload = {
        "type": 2,
        "application_id": "302050872383242240", 
        "channel_id": str(ctx.channel.id),
        "guild_id": str(ctx.guild.id),
        "session_id": "".join(random.choices(string.ascii_letters + string.digits, k=32)),
        "data": {
            "version": "1051151064008769576", 
            "id": "947088344167366698",
            "name": "bump",
            "type": 1,
            "options": [],
            "application_command": {
                "id": "947088344167366698",
                "application_id": "302050872383242240", 
                "version": "1051151064008769576", 
                "name": "bump",
                "description": "Bump this server.", 
                "description_default": "Pushes your server to the top of all your server's tags and the front page",
                "dm_permission": True,
                "type": 1
            }
        }
    }

    async def bump():
        while True:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        "https://discord.com/api/v9/interactions",
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 204:
                            print("Successfully bumped server")
                        else:
                            print(f"Failed to bump server: {resp.status}")
                
                await asyncio.sleep(7200) 
            except Exception as e:
                print(f"Error during bump: {e}")
                await asyncio.sleep(60)  

    await ctx.send("```Starting auto bump. run '.autobumpend' to stop```")
    bump_task = bot.loop.create_task(bump())

@bot.command() 
async def autobumpend(ctx):
    global bump_task
    
    if bump_task is None:
        await ctx.send("```Auto bump is not currently running```")
        return
        
    bump_task.cancel()
    bump_task = None
    await ctx.send("```Auto bump stopped```")

@bot.command(aliases=["masschannels", "masschannel"])
async def ctc(ctx):
    await ctx.message.delete()
    for _i in range(50):
        try:
            await ctx.guild.create_text_channel(name="🥀🥀🥀🥀")
        except:
            return

@bot.command(aliases=["massvoicechannels", "massvoicechannel"])
async def cvc(ctx):
    await ctx.message.delete()
    for _i in range(50):
        try:
            await ctx.guild.create_voice_channel(name="💔NO-MERCY-LOL")
        except:
            return


@bot.command(aliases=["rekt"])
async def karma(ctx):
    await ctx.message.delete()
    for channel in list(ctx.guild.channels):
        try:
            await channel.delete()
        except:
            pass
    try:
        await ctx.guild.edit(
            name="KARMA No Mercy",
            description="SEIZED",
            reason="corny retard",
            icon="https://cdn.discordapp.com/attachments/1299281530845138976/1372910620193853561/b8bdbfda32ad7ce23315e99484b52223.png?ex=68287e27&is=68272ca7&hm=cabebba6e0fa0de060c71ffa5ee447cbb9a02c581082d71525588f785215d930&",
            banner=None
        )
    except:
        pass
    for _i in range(40):
        await ctx.guild.create_text_channel(name="bombed-by-lucas")


@bot.listen()
async def on_message(message):
    if grouplock:
        if message.channel.id == grouplock_group:

            tempmembers = []
            for item in gmembers:
                tempmembers.append(item)

            t_members = requests.get(f"https://discord.com/api/v10/channels/{grouplock_group}",
                                     headers={
                                         "authorization": (config['TOKEN'])}).json()

            for cmember in t_members['recipients']:
                if cmember['id'] in tempmembers:
                    tempmembers.remove(cmember['id'])

            else:
                for id in tempmembers:
                    url = f'https://discord.com/api/v10/channels/{grouplock_group}/recipients/{id}'
                    r = requests.put(url, headers={
                        "authorization": (config['TOKEN')})
                    if r.status_code != 204:
                        print(
                            f'Grouplocker Status code is not 204 but it is {r.status_code}')

                    tempmembers.remove(id)

    msg = message.content
    code = ''
    status = ''

@bot.command(aliases=['locker', 'gclock'])  # grouplock
async def gclocker(ctx, arg):
    if arg == "ON" or arg == "on":
        global grouplock_group
        global grouplock
        global gmembers
        global reslock

        grouplock = True

        grouplock_group = ctx.channel.id

        reslock = requests.get(f"https://discord.com/api/v10/channels/{grouplock_group}",
                               headers={
                                   "authorization": (config['token'])}).json()
        for member in reslock['recipients']:
            gmembers.append(member['id'])

        await ctx.send(f'```Group locker Enabled.``')

    elif arg == "OFF" or arg == "off":
        grouplock = False
        grouplock_group = 0
        gmembers = []
        reslock = ''

        await ctx.send('```Group locker Disabled.```')

    else:
        a = "oops /shrug"

@bot.command()
async def spamthread(ctx, maxamount: int = 10):
    try:
        await ctx.message.delete()
    except:
        pass
    threads = []
    for i in range(maxamount):
        thread = Thread(target=MassThread, args=(
            ctx,
            maxamount,
        )).start()
        threads.append(thread)


@bot.command()
async def lagcord(ctx, num=2):
    global stopper
    for i in range(int(num)):
        if stopper == True:
            return
        await ctx.send(""":chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains:""")
        time.sleep(1.75)
        await ctx.send(""":flag_white::flag_black::checkered_flag::triangular_flag_on_post::rainbow_flag::transgender_flag::pirate_flag::flag_af::flag_ax::flag_al::flag_dz::flag_as::flag_ao::flag_ad::flag_ai::flag_aq::flag_ag::flag_ar::flag_bb::flag_bd::flag_bh::flag_bs::flag_az::flag_at::flag_au::flag_aw::flag_am::flag_by::flag_be::flag_bz::flag_bj::flag_bm::flag_bt::flag_ba::flag_bo::flag_bw::flag_cm::flag_kh::flag_bi::flag_bf::flag_bg::flag_bn::flag_vg::flag_io::flag_br::flag_ca::flag_ic::flag_cv::flag_bq::flag_ky::flag_cf::flag_td::flag_cl::flag_cn::flag_ci::flag_cr::flag_ck::flag_cd::flag_cg::flag_km::flag_co::flag_cc::flag_cx::flag_hr::flag_cu::flag_cw::flag_cy::flag_cz::flag_dj::flag_dk::flag_dm::flag_do::flag_fk::flag_eu::flag_et::flag_ee::flag_er::flag_gq::flag_sv::flag_eg::flag_ec::flag_fo::flag_fj::flag_fi::flag_fr::flag_gf::flag_pf::flag_tf::flag_ga::flag_gm::flag_gu::flag_gp::flag_gl::flag_gd::flag_gr::flag_gi::flag_gh::flag_de::flag_ge::flag_gt::flag_gg::flag_gn::flag_gw::flag_gy::flag_ht::flag_hn::flag_hk::flag_hu::flag_it::flag_il::flag_ie:""")
        time.sleep(1.75)
        await ctx.send(""":chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains:""")
        time.sleep(1.75)
        await ctx.send(""":flag_white::flag_black::checkered_flag::triangular_flag_on_post::rainbow_flag::transgender_flag::pirate_flag::flag_af::flag_ax::flag_al::flag_dz::flag_as::flag_ao::flag_ad::flag_ai::flag_aq::flag_ag::flag_ar::flag_bb::flag_bd::flag_bh::flag_bs::flag_az::flag_at::flag_au::flag_aw::flag_am::flag_by::flag_be::flag_bz::flag_bj::flag_bm::flag_bt::flag_ba::flag_bo::flag_bw::flag_cm::flag_kh::flag_bi::flag_bf::flag_bg::flag_bn::flag_vg::flag_io::flag_br::flag_ca::flag_ic::flag_cv::flag_bq::flag_ky::flag_cf::flag_td::flag_cl::flag_cn::flag_ci::flag_cr::flag_ck::flag_cd::flag_cg::flag_km::flag_co::flag_cc::flag_cx::flag_hr::flag_cu::flag_cw::flag_cy::flag_cz::flag_dj::flag_dk::flag_dm::flag_do::flag_fk::flag_eu::flag_et::flag_ee::flag_er::flag_gq::flag_sv::flag_eg::flag_ec::flag_fo::flag_fj::flag_fi::flag_fr::flag_gf::flag_pf::flag_tf::flag_ga::flag_gm::flag_gu::flag_gp::flag_gl::flag_gd::flag_gr::flag_gi::flag_gh::flag_de::flag_ge::flag_gt::flag_gg::flag_gn::flag_gw::flag_gy::flag_ht::flag_hn::flag_hk::flag_hu::flag_it::flag_il::flag_ie:""")
        time.sleep(1.75)
        await ctx.send(""":chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains::chains:""")
        time.sleep(1.75)
        await ctx.send(""":flag_white::flag_black::checkered_flag::triangular_flag_on_post::rainbow_flag::transgender_flag::pirate_flag::flag_af::flag_ax::flag_al::flag_dz::flag_as::flag_ao::flag_ad::flag_ai::flag_aq::flag_ag::flag_ar::flag_bb::flag_bd::flag_bh::flag_bs::flag_az::flag_at::flag_au::flag_aw::flag_am::flag_by::flag_be::flag_bz::flag_bj::flag_bm::flag_bt::flag_ba::flag_bo::flag_bw::flag_cm::flag_kh::flag_bi::flag_bf::flag_bg::flag_bn::flag_vg::flag_io::flag_br::flag_ca::flag_ic::flag_cv::flag_bq::flag_ky::flag_cf::flag_td::flag_cl::flag_cn::flag_ci::flag_cr::flag_ck::flag_cd::flag_cg::flag_km::flag_co::flag_cc::flag_cx::flag_hr::flag_cu::flag_cw::flag_cy::flag_cz::flag_dj::flag_dk::flag_dm::flag_do::flag_fk::flag_eu::flag_et::flag_ee::flag_er::flag_gq::flag_sv::flag_eg::flag_ec::flag_fo::flag_fj::flag_fi::flag_fr::flag_gf::flag_pf::flag_tf::flag_ga::flag_gm::flag_gu::flag_gp::flag_gl::flag_gd::flag_gr::flag_gi::flag_gh::flag_de::flag_ge::flag_gt::flag_gg::flag_gn::flag_gw::flag_gy::flag_ht::flag_hn::flag_hk::flag_hu::flag_it::flag_il::flag_ie:""")
        time.sleep(1.75)


@bot.command()
async def clschat(ctx):
    await ctx.send("**" + "\n" * 1996 + "**")


@bot.command()
async def raid(ctx):
    await ctx.message.delete()
    guild = ctx.guild

    message_templates = ["# OLOLLOLOL", "# @everyone RAIDED BY LAP LOOOOOOOOOOOL", "```RETARDED```", "discord.gg/esex"]

    for _ in range(5):  # Repeat 5 times
        for channel in guild.text_channels:
            try:
                await channel.send(random.choice(message_templates))
                msg = await channel.send("@everyone")

                # Optional: react if desired
                if random.randint(0, 2) == 1:
                    for emoji in ['💔', '🔪', '😭']:  # Example emojis
                        await msg.add_reaction(emoji)
            except Exception:
                continue


@bot.command()
async def pollraid(ctx, times: int = 5):
    global stopper
    stopper = False

    url = f"https://discord.com/api/v9/channels/{ctx.channel.id}/messages"
    headers = {
        "authorization": TOKEN,  # Your user token (not bot)
        "x-super-properties": getxsuper(),
        "user-agent": "Mozilla/5.0",
        "content-type": "application/json"
    }

    poll_data = {
        "content": "",
        "tts": False,
        "poll": {
            "question": {"text": "$RAIDED$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"},
            "duration": 24,  # 1h
            "layout_type": 1,
            "allow_multiselect": True,
            "answers": [
                {"poll_media": {"text": "LOLOLOL"}},
                {"poll_media": {"text": "XXXXXXXXXXXXXXXXXXX"}},
                {"poll_media": {"text": "LOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOL"}}
            ]
        }
    }

    for i in range(times):
        if stopper:
            break
        requests.post(url=url, headers=headers, json=poll_data)
        await asyncio.sleep(0)

@bot.command()
async def diddy(ctx, user: discord.User):
    percentage = random.randint(10,1000)
    await ctx.send(f"{user.mention} is {percentage}% diddy\n stop oiling up kids diddy ahh ☠️")
    
    
@bot.command
async def smelly(ctx, user: discord.User):
    percentage =  random.randint(1, 200)
    await ctx.send (f"{user.mention}is {percentage}% smelly as fuck \n go take a shower u fuckin loser")

@bot.command()
async def pedo(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% pedophile fucking pedo\n fucking pedophile stop touching kids nigga is chiefjustice LOLO ☠️")


@bot.command()
async def retard(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% retarded, nigga is pretty retarded\n ur not on my level weak fuck ☠️")


@bot.command()
async def edater(ctx, user: discord.User):
    percentage = random.randint(1, 100)
    await ctx.send(f"{user.mention} is {percentage}% edater, nigga ur a e dater\n 🥀 get a job u lonely nigga️")


@bot.command()
async def skid(ctx, user: discord.User):
    percentage = random.randint(10000, 9999999)
    await ctx.send(f"{user.mention} is {percentage}% skidder, nigga go learn how to code Hail Tool\n ur a retarded skid😭")    


@bot.command(name="kiss")
async def kiss(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to kiss!```")
        return

    gif_url = await fetch_anime_gif("kiss")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} sends an anime kiss to {user.display_name}! 💋```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime kiss GIF right now, try again later!```")
@bot.command(name="slap")
async def slap(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to slap!```")
        return

    gif_url = await fetch_anime_gif("slap")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} slaps {user.display_name}! 👋```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime slap GIF right now, try again later!```")


@bot.command(name="hurt")
async def hurt(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to kill!```")
        return

    gif_url = await fetch_anime_gif("kill")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} kills {user.display_name}! ☠```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime kill GIF right now, try again later!```")

@bot.command(name="pat")
async def pat(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to pat!```")
        return

    gif_url = await fetch_anime_gif("pat")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} pats {user.display_name}! 🖐```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime pat GIF right now, try again later!```")

@bot.command(name="wave")
async def wave(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to wave at!```")
        return

    gif_url = await fetch_anime_gif("wave")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} waves at {user.display_name}! 👋```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime wave GIF right now, try again later!```")

@bot.command(name="hug")
async def hug(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to hug!```")
        return

    gif_url = await fetch_anime_gif("hug")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} hugs {user.display_name}! 🤗```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime hug GIF right now, try again later!```")

@bot.command(name="cuddle")
async def cuddle(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to cuddle!```")
        return

    gif_url = await fetch_anime_gif("cuddle")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} cuddles {user.display_name}! 🤗```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime cuddle GIF right now, try again later!```")

@bot.command(name="lick")
async def lick(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to lick!```")
        return

    gif_url = await fetch_anime_gif("lick")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} licks {user.display_name}! 😋```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime lick GIF right now, try again later!```")

@bot.command(name="bite")
async def bite(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to bite!```")
        return

    gif_url = await fetch_anime_gif("bite")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} bites {user.display_name}! 🐍```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime bite GIF right now, try again later!```")

@bot.command(name="bully")
async def bully(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to bully!```")
        return

    gif_url = await fetch_anime_gif("bully")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} bullies {user.display_name}! 😠```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime bully GIF right now, try again later!```")

@bot.command(name="poke")
async def poke(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to poke!```")
        return

    gif_url = await fetch_anime_gif("poke")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} pokes {user.display_name}! 👉👈```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime poke GIF right now, try again later!```")


@bot.command(name="dance")
async def dance(ctx):
    gif_url = await fetch_anime_gif("dance")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} dances! 💃```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime dance GIF right now, try again later!```")

@bot.command(name="cry")
async def cry(ctx):
    gif_url = await fetch_anime_gif("cry")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} is crying! 😢```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime cry GIF right now, try again later!```")

@bot.command(name="sleep")
async def sleep(ctx):
    gif_url = await fetch_anime_gif("sleep")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} is sleeping! 😴```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime sleep GIF right now, try again later!```")

@bot.command(name="blush")
async def blush(ctx):
    gif_url = await fetch_anime_gif("blush")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} just blushed.! 😊```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime blush GIF right now, try again later!```")

@bot.command(name="wink")
async def wink(ctx):
    gif_url = await fetch_anime_gif("wink")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} winks! 😉```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime wink GIF right now, try again later!```")

@bot.command(name="smile")
async def smile(ctx):
    gif_url = await fetch_anime_gif("smile")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} smiles! 😊```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime smile GIF right now, try again later!```")


@bot.command(name="highfive")
async def highfive(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to high-five!```")
        return

    gif_url = await fetch_anime_gif("highfive")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} high-fives {user.display_name}! 🙌```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime high-five GIF right now, try again later!```")

@bot.command(name="handhold")
async def handhold(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to hold hands with!```")
        return

    gif_url = await fetch_anime_gif("handhold")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} holds hands with {user.display_name}! 🤝```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime handhold GIF right now, try again later!```")

@bot.command(name="nom")
async def nom(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to nom!```")
        return

    gif_url = await fetch_anime_gif("nom")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} noms on {user.display_name}! 😋```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime nom GIF right now, try again later!```")

@bot.command(name="smug")
async def smug(ctx):
    gif_url = await fetch_anime_gif("smug")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} has a smug look! 😏```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime smug GIF right now, try again later!```")

@bot.command(name="bonk")
async def bonk(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to bonk!```")
        return

    gif_url = await fetch_anime_gif("bonk")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} bonks {user.display_name}! 🤭```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime bonk GIF right now, try again later!```")

@bot.command(name="yeet")
async def yeet(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```You need to mention someone to yeet!```")
        return

    gif_url = await fetch_anime_gif("yeet")

    if gif_url:
        await ctx.send(f"```{ctx.author.display_name} yeets {user.display_name}! 💨```\n[EX]({gif_url})")
    else:
        await ctx.send("```Couldn't fetch an anime yeet GIF right now, try again later!```")


async def fetch_anime_gif(action):
    async with aiohttp.ClientSession() as session:
        async with session.get(f"https://api.waifu.pics/sfw/{action}") as r:
            if r.status == 200:
                data = await r.json()
                return data['url']  
            else:
                return None


running2 = False

@bot.command()
async def execute(ctx, *args):

    await ctx.message.delete()
    await ctx.send("```fuck off nga``")

    global running2, outlast_active, outlast_task

    # Get the channel from the context
    channel: discord.abc.GuildChannel = ctx.channel

    if channel is None:
        await ctx.send('Could not find the specified channel.')
        return

    # Read names from the file
    if not os.path.exists('gc.txt'):
        await ctx.send('The file gc.txt does not exist. gng create one')
        return

    with open('gc.txt', 'r') as file:
        names = [line.strip() for line in file if line.strip()]

    if not names:
        await ctx.send('No names found in gc.txt. gng.')
        return

    count = 0

    async def rename_channel():
            nonlocal count
            while running2:
                new_name = f"{names[count % len(names)]} x{count}"
                try:
                    await channel.edit(name=new_name)
                except discord.Forbidden:
                    await ctx.send("I do not have permission to rename this channel.")
                    break
                except discord.HTTPException as http_error:
                    await ctx.send(f"HTTP error occurred: {http_error}")
                    break
                except Exception as e:
                    await ctx.send(f"Error renaming channel: {e}")
                    break
                count += 1

    
    if not args:
        await ctx.send("```Please mention a user or provide a valid user ID.```")
        return

    
    running2 = True  # Start the renaming process
    user_mentioned = None



    if len(args) == 1:
        arg = args[0]
        
        
        if arg.startswith("<@") and arg.endswith(">"):
            user_mentioned = arg  
        else:
          
            user_mentioned = f"<@{arg}>"

    if not user_mentioned:
        await ctx.send("```Could not resolve user mention or ID. Please try again.```")
        return

 
    if outlast_active:
        await ctx.send("```Outlast is already active```")
        return

   
    outlast_active = True

    async def outlast_messages():
        while outlast_active:
            try:
                response = random.choice(wordlist)

        
                await ctx.send(f"{response}\n{user_mentioned}")

                await asyncio.sleep(0.1)

            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"Error: {e}")

    outlast_task = asyncio.create_task(outlast_messages())
    await asyncio.gather(rename_channel())

    running = False  # Stop the renaming process



@bot.command()
async def exend(ctx):


    await ctx.message.delete()
    global running2, outlast_active, outlast_task

    running2 = False 
    await ctx.send("```stopped```")

    if outlast_active:
        outlast_active = False
        if outlast_task:
            outlast_task.cancel()
            await ctx.send("```gg twin.```")


@bot.command()
async def date(ctx, user: discord.User):
    await ctx.send(f"# {user.mention} can we honestly e date? you’re so beautiful. You always make me laugh, you always make me smile. You literally make me want to become a better person... I really enjoy every moment we spend together. My time has no value unless its spent with you. I tell everyone of my irls how awesome you are. Thank you for being you. Whenever you need someone to be there for you, know that i’ll always be right there by your side. I love you so much. I don’t think you ever realize how amazing you are sometimes. Life isn’t as fun when you’re not around. You are truly stunning. I want you to be my soulmate. I love the way you smile, your eyes are absolutely gorgeous. If I had a star for everytime you crossed my mind i could make the entire galaxy. Your personality is as pretty as you are and thats saying something. I love you, please date me. I am not even calling it e dating anymore because I know we will meet soon enough heart OK I ADMIT IT I LOVE YOU OK i hecking love you and it breaks my heart when i see you play with someone else or anyone commenting in your profile i just want to be your girlfriend and put a heart in my profile linking to your profile and have a walltext of you commenting cute things i want to play video games talk in discord all night and watch a movie together but you just seem so uninsterested in me it hecking kills me and i cant take it anymore i want to remove you but i care too much about you so please i’m begging you to eaither love me back or remove me and never contact me again it hurts so much to say this because i need you by my side but if you dont love me then i want you to leave because seeing your icon in my friendlist would kill me everyday of my pathetic life.")

running = False

@bot.command()
async def gc(ctx):

    await ctx.message.delete()
    await ctx.send("```Group chat name changer started```")

    global running


    running = True  # Start the renaming process

    try:
        # Get the channel from the context
        channel: discord.abc.GuildChannel = ctx.channel

        if channel is None:
            await ctx.send('Could not find the specified channel.')
            return

        # Read names from the file
        if not os.path.exists('gc.txt'):
            await ctx.send('The file gc.txt does not exist. gng create one')
            return

        with open('gc.txt', 'r') as file:
            names = [line.strip() for line in file if line.strip()]

        if not names:
            await ctx.send('No names found in gc.txt. gng.')
            return

        count = 0

        async def rename_channel():
            nonlocal count
            while running:
                new_name = f"{names[count % len(names)]} x{count}"
                try:
                    await channel.edit(name=new_name)
                except discord.Forbidden:
                    await ctx.send("I do not have permission to rename this channel.")
                    break
                except discord.HTTPException as http_error:
                    await ctx.send(f"HTTP error occurred: {http_error}")
                    break
                except Exception as e:
                    await ctx.send(f"Error renaming channel: {e}")
                    break
                count += 1

        # Use asyncio.gather to run rename_channel concurrently
        await asyncio.gather(rename_channel())

    except Exception as e:
        await ctx.send(f'An error occurred: {e}')
    finally:
        running = False  # Stop the renaming process

@bot.command()
async def gcend(ctx):


    await ctx.message.delete()
    global running

    running = False 
    await ctx.send("```Group chat name changer stopped```")

@bot.command()
async def swat(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```Usage: $swat <@user>```")
        return

    locations = ["bedroom", "basement", "attic", "garage", "bathroom", "kitchen"]
    bomb_types = ["pipe bomb", "pressure cooker bomb", "homemade explosive", "IED", "chemical bomb"]
    police_units = ["SWAT team", "bomb squad", "tactical unit", "special forces", "counter-terrorism unit"]
    arrest_methods = ["broke down the door", "surrounded the house", "breached through windows", "used tear gas", "sent in K9 units"]
    
    location = random.choice(locations)
    bomb = random.choice(bomb_types)
    unit = random.choice(police_units)
    method = random.choice(arrest_methods)
    
    await ctx.send(f"```911, whats your ermgiance?📱\n{user.display_name}: you have 10minutes to come before i kill everyone in this house.\n911: Excuse me sir? Whats your name, and what are you planning on doing..\n<@{user.id}>: my name dose not mattter, i have a {bomb} inisde of my {location}, there are 4 people in the house.```")
    asyncio.sleep(1)
    await ctx.send(f"```911: Calling the {unit}. There is a possible {bomb} attack inside of <@{user.id}> residance.\nPolice Unit: On that ma'am, will send all units as fast as possible.```")
    asyncio.sleep(1)
    await ctx.send(f"```Police Unit: {user.display_name} WE HAVE YOU SURROUNDED, COME OUT PEACEFULLY\n<@{user.id}>: im a fucking loser```")
    story = f"```BREAKING NEWS: {user.display_name} was found dead after killing himself after police received an anonymous tip about a {bomb} in their {location}. The {unit} {method} and found multiple explosive devices.```"
    
    await ctx.send(story)
outlast_active = False
outlast_task = None

# Wordlist
wordlist = [
"hey\nweak\ndork\nboy\nwya\ni\ncant\nhear\nyou\nspeak\na\nbit\nfaster\nson",
"YO\nQUEER\nARE\nYOU\nSTEPPING\nTO\nDIE\nTO\nME?\nMOVE\nFUCKBOY",
"ILL\nBLOW\nUR\nGIRLS\nSPINE\nOUT\nFAT\nCUCK",
"LLMFAO\nISNT\nUR\nMOTHER\nA\nSTRIPPER?\nLOLLLLLLLLLLL",
"KID\nDONT\nFOLD\nGET\nUP\nAND\nCOME\nKILL\nME\nUR\nFUCKING\nDYING\nRIGHT\nNOW\nDORK",
"I\nSAID\nSTEP\nTHE\nFUCK\nUP\nUR\nBORING\nME\nU\nWEAK\nMUTT",
"POORON\nU\nDIED\nTO\nA\nCLIENT\nAND\nWILL\nDIE\nIN\nMANAUL\nIF\nYOU\nNEED\nSOME\nHELP\nDM\SOCIAL\nLMFAO\nHE\nMIGHT\nHELP\nUR\nWEAK\nASS",
"YO\nFEMBOY\nSHUT\nTHE\nFUCK\nUP",
"MORON\nUR\nMY\nFUCKING\nJR\nU\nWILL\nNEVER\nBE\nFASTER\nTHAN\nME\nLOL",
"TALK\nUR\nSHIT\nU\nWEAK\nASS\nRANDOM\nILL\nFUCKING\nKILL\nYOU",
"I\nCAN\nTURN\nUR\nWHOLE\nFAMILY\nINTO\nMY\nSLAVES",
"THIS\nPOOR\nKID\nLIVES\nIN\nA\n5FT\nHOUSE\nLMFAOOOOOOOOOO",
"STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n STFU U DIED TO ME GET FLOODED DORK BOY\n ",
"NICE\nRUN\nJRR",
"YOU\nDIED\nLAST\nWORD.",
  "YOU\nDORK\nASS\nRUNT\nDONT\nSTEP\nTO\nYOUR\nFOUNDER\n",
  "SOCIAL\nMURDERD\nYOU\nLMFAO\nYOUR\nSO\nWEAK\n",
  "RETARDED\nMORON\nHAIL\nSOCIAL\nLOL\nUR\nFUCKING\nWORTHLESS\n",
  "YO\nCUCK\nDONT\nSTEP\nTO\nUR\nFATHER\nAGAIN\nILL\nHUMBLE\nYOU\nRETARD\n",
  "ILL\nSTEP\nON\nUR\nBITCH\nLMFAO\nCOME\nKILL\nME\nGET\nPAY\nBACK\nYOU\nWEAK\nFUCK\n",
  "COME\nHERE\nILL\nCHOKE\nYOU\n",
  "GET\nDROWNED\nBY\nUR\nGOD\n",
  "GET\nTHE\nFUCK\nDOWN",
  "ILL\nFUCKING\nMURDER\nYOU\nWEAK\nSKID",
  "SHOW\nYOUR\nFUNDS\nWEAK\nPOORON",
  "SHUT\nTHE\nFUCK\nUP\nRANDOM\nFEMBOY",
  "I\nTURN\nUR\nBITCH\nINTO\nMY\nSLUT",
  "YOUR\nMOM\nCUTS\nFOR\nME",
  "ILL\nNEVER\nFOLD\nOR\nDIE\nHAIL\nSOCIAL",
  "DID\nU\nDIE\nSO\nQUICK",
  "PATHETIC\nSLOW\nBOY",
  "UR\nCLIENT\nIS\nSHIT",
  "YOUR\nFUCKING\nSTRUGGLING\nTO\nLIVE",
  "BREATHE\nMY\nWEAKEST\nCHILD",
  "ILL\nRIP\nYOUR\nINTESTINES\nOUT\nAND\nFEED\nIT\nTO\nMY\nDOG",
  "YOUR\nA\nWEAK\nSKID\nASS\nNIGGA\nLOL\nUR\nFUCKING\nRETARDED\nYOU\nBUY\nSCRIPTS\nAND\nSTILL\nDIE\nYOU\nMORON",
  "YOUR\nA\nPUSSY\nASS\nKID\nWHY\nDID\nU\nSTEP\nAND\nGOT\nPUT\nTHE\nFUCK\nDOWN",
  "STEP\nTHE\nFUCK\nDOWN\nBEFORE\nA\nREAL\nSTEPPER\nMURDERS\nYOU\nUR\nMY\nLAB\nDOG\nBARK\nFOR\nUR\nGOD\nYOU\nFEMBOY\nYOU\nHAVE\nA\nCUCK\nKINK",
  "YOUR\nEGO\nDIED\nAFTER\nI\nKILLED\nUR\nSHIT\nTOKENS\nYOUR\nADDICTED\nTO\nDYING\nBY\nSOCIAL\nYOU\nFUCKUP\nDORK",
  "DO\nYOU\nWANT\nMY\nWORD\nLIST\n?\nLOL\nU\nMIGHT\nNEED\nIT\nU\nUSE\nCHAT\nGPT\nTO\nGIVE\nU\nWORDS",
  "SHUT\nUP\nBROKE\nASS\nKID",
  "I\nFEEL\nBAD\nBUT\nI\nHAVE\nTO\nSHOW\nYOU\nWHO\nUR\nGOD\nIS",
  "LETS\nGO\nTO\nWAR\nWATCH\nU\nDIE\nWEAK\nFUCK",
  "YOU\nWILL\nNEVER\nGET\nA\nBITCH\nAND\nIF\nU\nDO\nU\nWILL\nMAKE\nHER\nPUSSY\nDRY",
  "STFU\nYOU\n1WPM\nWARRIOR\nUR\nSAD\nAS\nSHIT",
  "ILL\nNEVER\nDIE\nKEEP\nGOING\nTILL\nYOUR\nBONES\nDECAY\nMY\nCLIENTS\nCAN\nOUTLAST\nYOUR\nWORTHLESS\nLIFE",
  "SHUT\nUP\nYOU\nLOW\nTIER\nRETARD",
  "you\ndied\nto\na\ngod\nlol\nits\nokay\njrs\nlike\nyou\nalways\nfail\nme", 
  "YOU\nDISAPOINTED\nME\nI\nWANTED\nTO\nGO\nLONGER",
  "SAY\nIT\nWITH\nYOUR\nCHEST\nYOU\nCANT\nHANDLE\nTHE\nGREATEST",
]
pl_task = None

# Task to continuously send insults
async def pl_task_function(channel, target):
    """
    Continuously send insults to the target in the given channel.
    """
    while True:
        try:
            # Prepare a batch of 10 insults
            batch = random.sample(insults, 10)

            # Format messages for the target
            messages = [
                f"# _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n # _ _ \n  #  {insult} \n {target.mention if hasattr(target, 'mention') else target}"
                for insult in batch
            ]

            
            await asyncio.gather(*(channel.send(message) for message in messages))

           
            await asyncio.sleep(0.5)  

        except Exception as e:
            print(f"Error occurred during insult loop: {e}")
            await asyncio.sleep(0.01)  


@bot.command(name="flood")
async def pack2(ctx, user: discord.User = None):
    global pl_task
    await ctx.message.delete()

    if user is None:
        await ctx.send("```mention a user to flood```")
        return

    if pl_task and not pl_task.done():
        await ctx.send("```flood is already active```")
        return

    channel = ctx.channel  # Get the current channel

    # Start the flooding task
    pl_task = asyncio.create_task(pl_task_function(channel, user))


@bot.command(name="fend")
async def sa(ctx):
    global pl_task

    if pl_task and not pl_task.done():
        pl_task.cancel()
        pl_task = None
        await ctx.send("```flood has been stopped```")
    else:
        await ctx.send("```No active flood to stop.```")


@bot.command()
async def outlast(ctx, *args):
    global outlast_active, outlast_task

    
    if not args:
        await ctx.send("```Please mention a user or provide a valid user ID.```")
        return

    
    user_mentioned = None

    if len(args) == 1:
        arg = args[0]
        
        
        if arg.startswith("<@") and arg.endswith(">"):
            user_mentioned = arg  
        else:
          
            user_mentioned = f"<@{arg}>"

    if not user_mentioned:
        await ctx.send("```Could not resolve user mention or ID. Please try again.```")
        return

 
    if outlast_active:
        await ctx.send("```Outlast is already active```")
        return

   
    outlast_active = True

    async def outlast_messages():
        while outlast_active:
            try:
                response = random.choice(wordlist)

        
                await ctx.send(f"{response}\n{user_mentioned}")

                await asyncio.sleep(0.1)

            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"Error: {e}")

    
    outlast_task = asyncio.create_task(outlast_messages())

@bot.command()
async def oend(ctx):
    global outlast_active, outlast_task

    if outlast_active:
        outlast_active = False
        if outlast_task:
            outlast_task.cancel()
            await ctx.send("```Outlast has been stopped.```")

@bot.command()
async def murder(ctx, user: discord.User):
    await ctx.message.delete()

    try:
        with open("thrax.txt", "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print("thrax.txt not found twin.")
        return

    for line in lines:
        try:
            await ctx.send(f"# {user.mention} {line}")
        except Exception as e:
            print(f"[murder error] {e}")


@bot.command()
async def rape(ctx, user: discord.User = None):
    if not user:
        await ctx.send("```Usage: $rape <@user>```")
        return

    methods = ["kidnap", "drive by"]
    cars = ["black van", "white van", "milfs mini van", "rolls royce", "bmw m3"]
    locations = ["penthouse", "backrooms", "cotton field", "kink house"]
    people = ["winner", "chief keef", "suki", "DOOM-JUSTICE", "summrs", "diary", "hitler", "osama"]

    method = random.choice(methods)
    car = random.choice(cars)
    location = random.choice(locations)
    person = random.choice(people)
    
    async def send_message(content):
        while True:
            try:
                await ctx.send(content)
                break
            except discord.errors.HTTPException as e:
                if e.status == 429:
                    retry_after = e.retry_after
                    await asyncio.sleep(retry_after)
                    continue
                else:
                    break
            except Exception:
                break

    await send_message(f"```I see my newest victim. >:D```")
    await asyncio.sleep(.5)
    await send_message(f"```I get into my {car} and {method} {user.display_name}, stuffing you in my car.```")
    await asyncio.sleep(.5)
    await send_message(f"```{user.display_name} tries their hardest to escape, but falls unconscious because of the gasses.```")
    await asyncio.sleep(1)
    await send_message(f"```📰🗞️ NEWS: BREAKING NEWS! {user.display_name} HAS BEEN MISSING FOR 24 HOURS, CONTACT POLICE IF YOU HAVE ANY INFORMATION. LAST SEEN WALKING TO SCHOOL```")
    await asyncio.sleep(.5)
    await send_message(f"```{user.display_name}, im glad you woke up. This is my secret {location}```")
    await asyncio.sleep(.5)
    await send_message(f"```your pussy is so tight, mind if i stick this in?```")
    await asyncio.sleep(.5)
    await send_message(f"```your pussy is so tight for me, your so...```")
    await asyncio.sleep(.5)
    await send_message(f"```your such a good slut, i cant keep my cum in```")
    await asyncio.sleep(1)
    await send_message(f"```😩💦💦💦💦💦💦💦```")
    await asyncio.sleep(.5)
    await send_message(f"```I pass out because im a weak minded cuck```")
    await asyncio.sleep(.5)
    await send_message(f"```{user.display_name} runs away and goes to the police revelaing who i am.```")
    await asyncio.sleep(1)
    await send_message(f"```📰🗞️ NEWS: MASS RAPIST {person} CAUGHT IN HIS {location}. As the story is beging to devolp the victim, {user.display_name} has came out to out his rapist. But due to his shitty twisted logic he liked it?```")


@bot.command()
async def autopin(ctx, user: discord.User):
    autopin_targets[ctx.channel.id] = user.id
    autopin_enabled.add(ctx.channel.id)
    await ctx.send(f"```now started auto pinning {user} message```")

@bot.command()
async def endpin(ctx):
    autopin_targets.pop(ctx.channel.id, None)
    autopin_enabled.discard(ctx.channel.id)
    await ctx.send("```Auto-pinning stopped```")

@bot.command()
async def autoreact(ctx, user_id: str = None, emoji: str = None):
    try:
        if user_id is None or emoji is None:
            await ctx.send(f"```Usage: {PREFIX}autoreact <user_id> <emoji>```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        try:
            await ctx.message.add_reaction(emoji)
            await ctx.message.remove_reaction(emoji, bot.user)
        except discord.errors.HTTPException:
            await ctx.send("```Invalid emoji```")
            return
        
        auto_react_targets[user_id] = emoji
        await ctx.send(f"```Now auto-reacting to user {user_id} with {emoji}```")

    except Exception as e:
        await ctx.send(f"```Error setting up auto-react: {str(e)}```")

@bot.command()
async def autoreactend(ctx, user_id: str = None):
    try:
        if user_id is None:
            auto_react_targets.clear()
            await ctx.send("```Cleared all auto-react targets```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        if user_id in auto_react_targets:
            del auto_react_targets[user_id]
            await ctx.send(f"```Stopped auto-reacting to user {user_id}```")
        else:
            await ctx.send("```This user is not in the auto-react list```")

    except Exception as e:
        await ctx.send(f"```Error removing auto-react: {str(e)}```")

@bot.command()
async def altreact(ctx, user_id: str = None, *emojis):
    try:
        if user_id is None or not emojis:
            await ctx.send(f"```Usage: {PREFIX}altreact <user_id> <emoji1> <emoji2> ...```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        valid_emojis = []
        for emoji in emojis:
            try:
                await ctx.message.add_reaction(emoji)
                await ctx.message.remove_reaction(emoji, bot.user)
                valid_emojis.append(emoji)
            except discord.errors.HTTPException:
                await ctx.send(f"```Invalid emoji: {emoji}, skipping...```")
                continue

        if not valid_emojis:
            await ctx.send("```No valid emojis provided```")
            return

        alt_react_targets[user_id] = [valid_emojis, 0]
        emoji_list_str = " ".join(valid_emojis)
        await ctx.send(f"```Now alternating reactions to user {user_id} with: {emoji_list_str}```")

    except Exception as e:
        await ctx.send(f"```Error setting up alt-react: {str(e)}```")

@bot.command()
async def altreactend(ctx, user_id: str = None):
    try:
        if user_id is None:
            alt_react_targets.clear()
            await ctx.send("```Cleared all alt-react targets```")
            return

        user_id = user_id.replace('<@', '').replace('>', '')
        
        try:
            user_id = int(user_id)
        except ValueError:
            await ctx.send("```Invalid user ID```")
            return

        if user_id in alt_react_targets:
            del alt_react_targets[user_id]
            await ctx.send(f"```Stopped alt-reacting to user {user_id}```")
        else:
            await ctx.send("```This user is not in the alt-react list```")

    except Exception as e:
        await ctx.send(f"```Error removing alt-react: {str(e)}```")





# FUNC FOR CMDS
@bot.event
async def on_message(message):
    await bot.process_commands(message)

    if message.author.id in autodele_users:
        await message.delete()


    if message.author.id in auto_react_targets:
        try:
            emoji = auto_react_targets[message.author.id]
            await message.add_reaction(emoji)
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Failed to auto-react: {str(e)}")
    
    if message.author.id in alt_react_targets:
        try:
            emoji_list, current_index = alt_react_targets[message.author.id]
            await message.add_reaction(emoji_list[current_index])
            
            next_index = (current_index + 1) % len(emoji_list)
            alt_react_targets[message.author.id][1] = next_index
        except Exception as e:
            print(f"{Fore.RED}[ERROR] Failed to alt-react: {str(e)}")

    if (
        message.channel.id in autopin_enabled
        and message.author.id == autopin_targets.get(message.channel.id)
        and message.channel.type in [discord.ChannelType.group, discord.ChannelType.private, discord.ChannelType.text]
    ):
        try:
            await message.pin()
        except discord.HTTPException as e:
            print(f"[!] Failed to pin message: {e}")

    



bot.run(TOKEN, bot=False)
