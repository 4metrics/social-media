# Padrão sonoro da 4metrics para Reels e animados.
# Trilha: kit/audio/trilha-4metrics.mp3 (92 BPM, Rhodes, baixo e groove leve). Alternativa mais rápida: trilha-4metrics-energia.mp3.
# Assinatura sonora: kit/audio/logo-4metrics.mp3 (4 plucks subindo = os 4 pontos do símbolo + grave), sempre na tela final.
# Efeitos: whoosh em cada troca de tela, pop quando um card entra, swipe em riscos e destaques.
# Mix: trilha -14 LUFS sem narração; com narração a trilha desce para ~18% e a voz fica na frente.
# Uso: python3 trilha4m.py video.mp4 saida.mp4 --cortes 2.5,7.7 --pops 0.4,13.7 --swipes 11.0 [--narracao voz.mp3]
import argparse, os, subprocess

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audio")
TRILHA, LOGO = f"{A}/trilha-4metrics.mp3", f"{A}/logo-4metrics.mp3"
WHOOSH, POP, SWIPE = f"{A}/whoosh.wav", f"{A}/pop.wav", f"{A}/swipe.wav"
INICIO_TRILHA = 0.0  # trilha padrão (92 BPM, quente) já começa no groove


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def mix(video, out, cortes=(), pops=(), swipes=(), narracao=None):
    T = dur(video)
    logo_t = max(T - 2.1, 0)
    ins = ["-i", video, "-ss", str(INICIO_TRILHA), "-i", TRILHA]
    vol = 0.18 if narracao else 0.85
    fl = [f"[1:a]aresample=48000,atrim=0:{logo_t + 0.6:.2f},volume={vol},afade=t=out:st={logo_t - 0.4:.2f}:d=1.0[m]"]
    lab = ["[m]"]
    ev = [(WHOOSH, t - 0.3) for t in cortes] + [(POP, t) for t in pops] + [(SWIPE, t) for t in swipes] + [(LOGO, logo_t)]
    if narracao:
        ev.append((narracao, 0))
    for i, (f, t) in enumerate(ev):
        ins += ["-i", f]
        d = int(max(t, 0) * 1000)
        gain = "volume=1.0" if f != LOGO else "volume=1.1"
        fl.append(f"[{i + 2}:a]aresample=48000,aformat=channel_layouts=stereo,{gain},adelay={d}|{d}[e{i}]")
        lab.append(f"[e{i}]")
    fl.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,loudnorm=I=-14:TP=-1.0[a]")
    tmp = out[:-4] + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{T:.2f}", "-movflags", "+faststart", tmp, "-loglevel", "error"], check=True)
    os.replace(tmp, out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("out")
    f = lambda s: [float(x) for x in s.split(",") if x]
    ap.add_argument("--cortes", type=f, default=[]); ap.add_argument("--pops", type=f, default=[])
    ap.add_argument("--swipes", type=f, default=[]); ap.add_argument("--narracao")
    a = ap.parse_args()
    mix(a.video, a.out, a.cortes, a.pops, a.swipes, a.narracao)
