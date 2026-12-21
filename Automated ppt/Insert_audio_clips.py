from mutagen import File as MutagenFile
from pptx.util import Inches
from lxml import etree


def get_audio_duration(audio_path):
    audio = MutagenFile(audio_path)

    if audio is None:
        raise ValueError(f"Could not read audio file: {audio_path}")

    return audio.info.length


def get_audio_mime(audio_path):
    extension = audio_path.lower().split(".")[-1]

    mime_types = {
        "mp3": "audio/mpeg",
        "wav": "audio/wav",
        "m4a": "audio/mp4",
    }

    if extension not in mime_types:
        raise ValueError(f"Unsupported audio format: {extension}")

    return mime_types[extension]


def set_audio_autoplay(slide, audio_shape):
    # Get the ID of the audio shape
    shape_id = audio_shape.shape_id

    # Find the audio target in the slide timing XML
    targets = slide.element.xpath(
        f'.//p:timing//p:video//p:spTgt[@spid="{shape_id}"]'
    )

    if not targets:
        raise ValueError("Could not find audio timing target in slide XML.")

    # Locate the audio timing condition
    target = targets[0]
    media_node = target.getparent().getparent()

    timing_node = media_node.find(
        "{http://schemas.openxmlformats.org/presentationml/2006/main}cTn"
    )

    condition = timing_node.find(
        ".//{http://schemas.openxmlformats.org/presentationml/2006/main}cond"
    )

    # Delay = 0 means autoplay as soon as the slide begins
    condition.set("delay", "0")


def set_slide_duration(slide, duration_seconds):
    P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

    slide_xml = slide.element

    # Remove existing transition if present
    for child in list(slide_xml):
        if child.tag == f"{{{P_NS}}}transition":
            slide_xml.remove(child)

    # Create the transition element
    transition = etree.Element(
        f"{{{P_NS}}}transition"
    )

    # Set automatic slide advancement in milliseconds
    transition.set("advTm", str(int(duration_seconds * 1000)))

    # Insert before timing or extLst, preserving XML element order
    insert_index = len(slide_xml)

    for i, child in enumerate(slide_xml):
        if child.tag in (
            f"{{{P_NS}}}timing",
            f"{{{P_NS}}}extLst",
        ):
            insert_index = i
            break

    slide_xml.insert(insert_index, transition)