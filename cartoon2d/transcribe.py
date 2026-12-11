"""Voice-over -> timed words.

Three modes, chosen automatically:
1. script.txt given  -> the script is aligned on the audio (exact spelling, punctuation and quotes kept).
   If a Whisper model is available, Whisper word timings are used for the alignment, otherwise the
   energy/pause aligner of director/audio_align.py.
2. no script, Whisper available -> full automatic transcription with word timestamps
   (faster-whisper; model from env WHISPER_MODEL = name or local path, default "small").
3. neither -> explicit error explaining how to enable Whisper or add a script.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "director"))
import audio_align  # noqa: E402


def _whisper_model():
    try:
        from faster_whisper import WhisperModel
    except Exception:
        return None
    name = os.environ.get("WHISPER_MODEL", "medium")
    try:
        return WhisperModel(name, device="cpu", compute_type="int8")
    except Exception as e:
        print(f"[transcribe] Whisper model '{name}' unavailable: {str(e).splitlines()[0][:160]}", file=sys.stderr)
        return None


def whisper_words(audio, lang="fr"):
    model = _whisper_model()
    if model is None:
        return None
    # decode with ffmpeg ourselves (independent of the PyAV version faster-whisper ships with)
    pcm = audio_align.load_pcm(audio)          # 16 kHz mono float32
    segs, _ = model.transcribe(pcm, word_timestamps=True, language=os.environ.get("WHISPER_LANG", lang),
                               vad_filter=True)
    out = []
    for s in segs:
        for w in s.words:
            raw = w.word.strip()
            if not raw:
                continue
            m = re.search(r"([.!?…,;:]+)$", raw)
            punct = m.group(1) if m else ""
            core = re.sub(r"[.!?…,;:«»\"“”]+", "", raw)
            if not core:
                if out and punct:
                    out[-1]["punct"] += punct
                continue
            if out and core.startswith("'"):          # Whisper splits elisions: "qu" + "'il"
                out[-1]["word"] += core
                out[-1]["display"] += raw.strip("«»\"“”")
                out[-1]["punct"] = punct
                out[-1]["end"] = float(w.end)
                continue
            out.append({"word": core, "display": raw.strip("«»\"“”"), "punct": punct,
                        "start": float(w.start), "end": float(w.end)})
    return out


def transcribe(audio, script_text=None):
    """returns (words, duration, method, script_text)"""
    duration = audio_align.ffprobe_duration(audio)
    if script_text and script_text.strip():
        if os.environ.get("WHISPER_MODEL") is None and _whisper_available_quietly():
            os.environ["WHISPER_MODEL"] = "small"
        a = audio_align.analyze(audio, script_text)
        return a["words"], duration, "script+" + a["method"], script_text
    ws = whisper_words(audio)
    if ws:
        text = " ".join(w["display"] for w in ws)
        return ws, duration, "whisper", text
    raise SystemExit(
        "\n[transcribe] Impossible de transcrire automatiquement : aucun modèle Whisper disponible.\n"
        "  • Soit ajoutez le texte de la voix off dans input/script.txt (alignement automatique sur l'audio),\n"
        "  • soit installez un modèle Whisper : `pip install faster-whisper` puis, avec accès à huggingface.co,\n"
        "    le modèle se télécharge tout seul au premier lancement (ou WHISPER_MODEL=/chemin/vers/modele).\n")


def _whisper_available_quietly():
    try:
        import faster_whisper  # noqa: F401
    except Exception:
        return False
    # only if the model is already cached locally (no network attempt in script mode)
    cache = os.path.expanduser("~/.cache/huggingface/hub")
    return os.path.isdir(cache) and any("whisper" in d for d in os.listdir(cache))
