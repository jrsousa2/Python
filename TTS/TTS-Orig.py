# USING THIS CODE TO PRODUCE TTS IN EN FOR EARTH FROM THE MOON VIDEO
import asyncio
import edge_tts

async def main(lang, txt):
    if lang=="PT":
        tts = edge_tts.Communicate("Olá, isso é um teste de voz.",voice="pt-BR-AntonioNeural")
    else:
        tts = edge_tts.Communicate(txt, voice="en-US-AndrewNeural", rate="-15%")   # rate="+10%" (this speeds up the rhythm)
    await tts.save(fr"D:\Videos\Earth\audio1({lang}).mp3")

txt = """Imagine standing on the surface of the Moon, beneath a pitch-black sky. In front of you, the lunar ground stretches away in every direction: ancient craters, ridges, and fine grey dust, all lit by the distant Sun.

Then you look up. Earth hangs above the horizon.

From the Moon, our planet looks enormous. Its apparent diameter is about three-point-seven times the apparent diameter of the Moon as seen from Earth. You would see a globe of blue oceans, bright clouds, and continents, surrounded by a thin blue atmospheric edge.

But what about the city lights on Earth's night side? Could you pick out New York, London, or Tokyo with your own eyes?

Here is the surprising correction: probably not. The city lights are far too faint to stand out to the unaided human eye from the Moon. They are easily photographed from much closer to Earth, but the Moon is roughly a thousand times farther away than a low-orbiting spacecraft. Because light becomes dramatically fainter with distance, those familiar glowing patterns would be lost in the glare and contrast of the Earth itself.

So the golden networks in this visualization are an artistic enhancement. They show where human settlements are concentrated, not what an astronaut would literally see with the naked eye. A sufficiently sensitive camera and careful image processing could make a very different kind of observation possible, but it would not look like this unaided view.

What an astronaut really would see is still extraordinary: a bright, living world suspended in blackness. The clouds would shift. The blue atmosphere would trace the edge of the planet. Depending on the geometry, part of Earth would be in darkness while the sunlit portion shone brilliantly.

From that distance, borders disappear. The lights of cities become a reminder of something larger: billions of people sharing one small world.

And from the quiet surface of the Moon, Earth would look both immense and incredibly fragile.
."""

asyncio.run(main("US", txt))