"""Synthetic Azerbaijani voice: espeak-ng 'az' phonemes -> Turkish piper neural voice.
No Azerbaijani neural voice could be downloaded in the build environment, so the Azerbaijani
pronunciation (espeak-ng) drives a Turkish neural voice; phonemes Turkish lacks are mapped to the
nearest Turkish sound."""
import os, sys, json, wave, numpy as np, piper
from piper import PiperVoice, SynthesisConfig
from piper.phonemize_espeak import EspeakPhonemizer
PH = EspeakPhonemizer(os.path.join(os.path.dirname(piper.__file__), 'espeak-ng-data'))
MAP = {'ə':'æ','x':'h','c':'k','ɣ':'ɡ','ʲ':'','ɒ':'o','ɐ':'a','ʌ':'a','ɹ':'ɾ','w':'v',';':',',':':','}
def az_phonemes(text):
    out=[]
    for sent in PH.phonemize('az', text):
        s=''.join(sent).replace('ç','k').replace('ç','k')
        s=''.join(MAP.get(ch,ch) for ch in s)
        ph=list(s)
        if ph and ph[-1] in '.!?':  # a short pause before the stop keeps the last consonant from being clipped
            ph=ph[:-1]+[',',' ',ph[-1]]
        out.append(ph)
    return out
def synth(voice, text, path, length_scale=1.08, pause=0.32, tail=0.45):
    sr=voice.config.sample_rate; cfg=SynthesisConfig(length_scale=length_scale, noise_scale=0.6, noise_w_scale=0.7)
    chunks=[]
    for ph in az_phonemes(text):
        ids=voice.phonemes_to_ids(ph)
        a=voice.phoneme_ids_to_audio(ids, cfg)
        chunks += [a, np.zeros(int(sr*pause), dtype=np.float32)]
    audio=np.concatenate([np.zeros(int(sr*0.15),dtype=np.float32)]+chunks[:-1]+[np.zeros(int(sr*tail),dtype=np.float32)])
    audio=audio/ max(1e-6, np.abs(audio).max())*0.89
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((audio*32767).astype(np.int16).tobytes())
    return len(audio)/sr
if __name__=='__main__':
    model=sys.argv[1]; voice=PiperVoice.load(model)
    print(synth(voice, sys.argv[2], sys.argv[3]))
