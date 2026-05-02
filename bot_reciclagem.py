import discord
from discord.ext import commands, tasks
import random
import datetime

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

CANAL_ID = 123456789012345678  # coloque o ID do canal

# Controle de ativação
dicas_ativas = True

# Dicas ecológicas
dicas = [
    "Use garrafas reutilizáveis.",
    "Evite sacolas plásticas.",
    "Economize água no banho.",
    "Separe o lixo reciclável.",
    "Desligue aparelhos da tomada."
]

# Perguntas e respostas simples
duvidas = {
    "como economizar agua": "Tome banhos mais curtos e feche a torneira ao escovar os dentes.",
    "como reciclar": "Separe plástico, papel, vidro e metal e descarte corretamente.",
    "o que é sustentabilidade": "É usar recursos naturais sem prejudicar o futuro do planeta."
}

# =========================
# EVENTO
# =========================
@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')
    enviar_dicas.start()

# =========================
# LOOP DE HORÁRIOS
# =========================
@tasks.loop(minutes=1)
async def enviar_dicas():
    global dicas_ativas

    if not dicas_ativas:
        return

    agora = datetime.datetime.now()

    horarios = [(10, 50), (13, 40), (21, 10)]

    if (agora.hour, agora.minute) in horarios:
        canal = bot.get_channel(CANAL_ID)
        if canal:
            await canal.send(f"🌱 Dica ecológica: {random.choice(dicas)}")

# =========================
# COMANDOS
# =========================

# Ativar dicas
@bot.command()
async def ativardicas(ctx):
    global dicas_ativas
    dicas_ativas = True
    await ctx.send("✅ Dicas automáticas ATIVADAS!")

# Desativar dicas
@bot.command()
async def desativardicas(ctx):
    global dicas_ativas
    dicas_ativas = False
    await ctx.send("❌ Dicas automáticas DESATIVADAS!")

# Reciclagem
@bot.command()
async def reciclagem(ctx):
    await ctx.send(
        "♻️ Reciclável:\n"
        "- Papel\n- Plástico\n- Vidro\n- Metal\n\n"
        "🚫 Não reciclável:\n"
        "- Papel sujo\n- Espelho\n- Cerâmica"
    )

# Ajuda
@bot.command()
async def ajuda(ctx):
    await ctx.send(
        "🌍 Comandos disponíveis:\n\n"
        "!ativardicas - liga dicas automáticas\n"
        "!desativardicas - desliga dicas\n"
        "!reciclagem - mostra o que pode reciclar\n"
        "!duvida <pergunta> - faz uma pergunta\n\n"
        "💡 Exemplos de dúvidas:\n"
        "- como economizar agua\n"
        "- como reciclar\n"
        "- o que é sustentabilidade"
    )

# Responder dúvidas
@bot.command()
async def duvida(ctx, *, pergunta):
    pergunta = pergunta.lower()

    if pergunta in duvidas:
        await ctx.send(f"🌱 {duvidas[pergunta]}")
    else:
        await ctx.send("❓ Não sei essa ainda... tente outra ou use !ajuda")

# =========================
bot.run("SEU_TOKEN_AQUI")
