import discord
import os
import random
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

# ---------------- PATO ALEATÓRIO ----------------

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command()
async def duck(ctx):
    """Envia uma imagem aleatória de pato"""
    image_url = get_duck_image_url()
    await ctx.send(image_url)

# ---------------- COMANDOS BÁSICOS ----------------

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    await ctx.send(f'{member.name} entrou em {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def roll(ctx, dice: str):
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Formato precisa ser NdN! Exemplo: 2d6')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

# ---------------- GRUPO COOL ----------------

@bot.group()
async def cool(ctx):
    if ctx.invoked_subcommand is None:
        await ctx.send(f'Não, {ctx.subcommand_passed} não é cool')

@cool.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="Sem motivo"):
    await member.ban(reason=reason)
    await ctx.send(f'{member} foi banido. Motivo: {reason}')

# ---------------- DAR CARGO ----------------

@bot.command()
@commands.has_permissions(manage_roles=True)
async def darcargo(ctx, member: discord.Member, role: discord.Role):
    await member.add_roles(role)
    await ctx.send(f'O cargo {role.name} foi dado para {member.mention}')

# ---------------- MEMES ----------------

@bot.command()
async def meme(ctx):
    lista = os.listdir('images')
    imagem_escolhida = random.choice(lista)

    with open(f'images/{imagem_escolhida}', 'rb') as f:
        picture = discord.File(f)

    await ctx.send(file=picture)

# ---------------- COMANDOS DE RECICLAGEM ----------------

@bot.group()
async def reciclar(ctx):
    """Grupo de comandos ecológicos"""
    if ctx.invoked_subcommand is None:
        await ctx.send(
            "♻️ **Comandos de reciclagem:**\n"
            "/reciclar reciclagem [item]\n"
            "/reciclar organizacao\n"
            "/reciclar dicaeco\n"
            "/reciclar decomposicao [item]"
        )

@reciclar.command()
async def reciclagem(ctx, item: str):
    item = item.lower()

    if "plastico" in item or "garrafa" in item:
        await ctx.send("♻️ Plásticos devem ir no lixo reciclável de plástico.")

    elif "papel" in item:
        await ctx.send("📄 Papéis devem ir no lixo reciclável de papel.")

    elif "vidro" in item:
        await ctx.send("🍾 Vidros devem ir no lixo reciclável de vidro.")

    elif "metal" in item or "lata" in item:
        await ctx.send("🥫 Metais devem ir no lixo reciclável de metal.")
        
    elif "caixa de pizza" in item:
        await ctx.send("🍕 Se a caixa estiver limpa, vai para reciclagem de papel. Se estiver engordurada, vai para o lixo comum.")

    elif "copo descartavel" in item or "copo plastico" in item:
        await ctx.send("🥤 Copos descartáveis são de plástico e devem ir no lixo reciclável de plástico.")

    elif "espelho" in item:
        await ctx.send("🪞 Espelhos não podem ir na reciclagem de vidro. Devem ser descartados no lixo comum ou em ecopontos.")

    elif "lampada" in item:
        await ctx.send("💡 Lâmpadas devem ser levadas a pontos de coleta especiais ou lojas de materiais elétricos.")

    elif "pilha" in item or "bateria" in item:
        await ctx.send("🔋 Pilhas e baterias devem ser descartadas em pontos de coleta específicos, como supermercados ou lojas de eletrônicos.")

    elif "isopor" in item:
        await ctx.send("📦 Isopor é um tipo de plástico, mas nem todas as cidades reciclam. Se houver coleta, coloque no plástico.")

    elif "guardanapo" in item:
        await ctx.send("🧻 Guardanapos usados não podem ser reciclados. Devem ir para o lixo comum ou orgânico.")

    elif "caixa de leite" in item or "tetra pak" in item:
        await ctx.send("🥛 Caixas de leite (Tetra Pak) devem ser lavadas e colocadas no lixo reciclável.")

    elif "tampa de garrafa" in item or "tampa plastica" in item:
        await ctx.send("🧴 Tampas plásticas podem ser recicladas e devem ir no lixo de plástico.")

    elif "canudo" in item:
        await ctx.send("🥤 Canudos normalmente não são recicláveis e devem ir no lixo comum.")
    else:
        await ctx.send("❓ Não sei como reciclar esse item.")

@reciclar.command()
async def organizacao(ctx):
    dicas = [
        "🧹 Separe 5 minutos por dia para organizar seu quarto.",
        "📚 Guarde livros e materiais após usar.",
        "🗂 Use caixas organizadoras.",
        "🧺 Separe roupas limpas e sujas.",
        "📅 Faça uma lista de tarefas."
    ]
    await ctx.send(random.choice(dicas))

@reciclar.command()
async def dicaeco(ctx):
    dicas = [
        "🌱 Desligue as luzes quando sair.",
        "🚿 Tome banhos mais curtos.",
        "🛍 Use sacolas reutilizáveis.",
        "📄 Use os dois lados do papel.",
        "🔌 Tire aparelhos da tomada."
    ]
    await ctx.send(random.choice(dicas))

@reciclar.command()
async def decomposicao(ctx, item: str):
    item = item.lower()

    if "papel" in item:
        await ctx.send("📄 O papel leva **3 a 6 meses** para se decompor.")
    elif "plastico" in item:
        await ctx.send("🧴 O plástico pode levar **até 400 anos** para se decompor.")
    elif "vidro" in item:
        await ctx.send("🍾 O vidro pode levar **mais de 4.000 anos**.")
    elif "lata" in item or "metal" in item:
        await ctx.send("🥫 Latas levam cerca de **50 a 200 anos**.")
    elif "banana" in item:
        await ctx.send("🍌 Cascas de banana levam **2 a 5 semanas**.")
    else:
        await ctx.send("❓ Não tenho informação sobre esse item.")

# ---------------- MENU DE COMANDOS BONITO ----------------

@bot.command()
async def comandos(ctx):

    embed = discord.Embed(
        title="📜 Lista de Comandos do Bot",
        description="Aqui estão os comandos disponíveis:",
        color=discord.Color.purple()
    )

    embed.add_field(
        name="🤖 Comandos Gerais",
        value="""
/hello
/heh
/roll
/joined
/duck
/meme
""",
        inline=False
    )

    embed.add_field(
        name="♻️ Comandos de Reciclagem",
        value="""
/reciclar reciclagem [item]
/reciclar organizacao
/reciclar dicaeco
/reciclar decomposicao [item]
""",
        inline=False
    )

    embed.add_field(
        name="⚙️ Administração",
        value="""
/cool ban
/darcargo
""",
        inline=False
    )

    embed.set_footer(text="🌱 Bot ecológico de organização e reciclagem")

    await ctx.send(embed=embed)


bot.run("Token")
