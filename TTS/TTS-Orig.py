import asyncio
import edge_tts

async def main(lang):
    if lang=="PT":
        tts = edge_tts.Communicate("Olá, isso é um teste de voz.",voice="pt-BR-AntonioNeural")
    else:
        tts = edge_tts.Communicate("Hey there, how is it going? My name is Andrew.", voice="en-US-AndrewNeural", rate="+10%")    
    await tts.save(f"D:\Videos\\n8n\\audio1({lang}).mp3")

asyncio.run(main("US"))