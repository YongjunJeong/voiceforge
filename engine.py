import os
import torch
from pydub import AudioSegment
from pydub.effects import normalize
from transformers import pipeline
from f5_tts.api import F5TTS


F5_MODEL_NAME = "F5TTS_v1_Base"


def get_device() -> str:
    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def convert_to_wav(audio_path: str) -> str | None:
    """Convert audio to wav and normalize volume. Caches the result by mtime.

    Always normalizes (even if already .wav) to ensure consistent volume
    for TTS reference audio quality.
    """
    file_name, _ = os.path.splitext(audio_path)
    target_path = f"{file_name}_converted.wav"

    if os.path.exists(target_path) and os.path.getmtime(target_path) >= os.path.getmtime(audio_path):
        return target_path

    try:
        audio = normalize(AudioSegment.from_file(audio_path))
        audio.export(target_path, format="wav")
        return target_path
    except Exception as e:
        print(f"[!] Audio conversion error: {e}")
        return None


def load_tts_model(device: str) -> F5TTS:
    """Load F5-TTS. Weights auto-download from HuggingFace on first run."""
    print(f"[*] Loading F5-TTS ({F5_MODEL_NAME}) on {device}...")
    model = F5TTS(model=F5_MODEL_NAME, device=device)
    print("[*] TTS model loaded.")
    return model


def generate_speech(
    model: F5TTS,
    text: str,
    ref_audio: str,
    ref_text: str,
    seed: int = -1,
    speed: float = 1.0,
):
    """Run F5-TTS voice-clone inference. Returns (waveform, sample_rate)."""
    wav, sr, _ = model.infer(
        ref_file=ref_audio,
        ref_text=ref_text,
        gen_text=text,
        seed=seed,
        speed=speed,
        remove_silence=False,
    )
    return wav, sr


def load_stt_model(device: str):
    """Load Whisper-tiny for auto-transcription of reference audio."""
    print("[*] Loading Whisper-tiny STT model...")
    model = pipeline(
        "automatic-speech-recognition",
        model="openai/whisper-tiny",
        device=device,
    )
    print("[*] STT model loaded.")
    return model
