import discord
from discord.ext import commands
from modello import funghi


# diamo i permessi al bot
intents = discord.Intents.default()
# diamo il permesso di leggere i messaggi
intents.message_content = True

# Creaiamo il nostro bot dandogli i permessi
bot = commands.Bot(command_prefix="$", intents=intents)

# creiamo evento che quando il bot si connette facciamo un print
@bot.event
async def on_ready():
    print(f"Bot {bot.user} connesso!")

@bot.command()
async def controllo_immagine(ctx):
    # prendo le immagini allegate nel messaggio di discord
    immagini = ctx.message.attachments
    # ciclo ogni immagine per recuperarmi il nome di ogni immagine
    for immagine in immagini:
        nome_file = immagine.filename
        # salviamo la immagine nella cartella creata 'le_mie_immagini'
        await immagine.save(f"le_mie_immagini/{nome_file}")
        # mandiamo il messaggio all'utente per dire che l'immagine e' stata salvata
        await ctx.send(f"Abbiamo salvato l'immagine {nome_file}")


      

        classe, percentuale=funghi("labels.txt", f"le_mie_immagini/{nome_file}", "keras_model.h5")

        await ctx.send(f"la tua immagine è un/una, {classe}, ne siamo sicuri al, {percentuale}")


bot.run("il tuo token")