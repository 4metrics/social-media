from v5 import *
LG="/home/claude/hub-4metrics/public/logos"
def gpt(q, a, tools=None):
    """ChatGPT-style window: white, prompt bubble right, plain answer left."""
    body=f'''<div style="background:#fff;border-radius:28px;overflow:hidden;font-family:Inter">
<div style="height:70px;display:flex;align-items:center;gap:12px;padding:0 28px;border-bottom:1px solid #ECECEC;font:600 24px Inter;color:#0D0D0D">{img(LG+"/chatgpt.svg",30)} ChatGPT</div>
<div style="padding:30px 32px;display:grid;gap:24px">
<div style="justify-self:end;background:#F4F4F4;border-radius:26px;padding:18px 24px;font-size:25px;color:#0D0D0D;max-width:620px">{q}</div>
{"".join(f'<div style="display:inline-flex;align-items:center;gap:10px;justify-self:start;background:#F7F7F8;border:1px solid #E5E5E5;border-radius:12px;padding:10px 16px;font:500 21px Inter;color:#333">{SYM(20,dots=NAVY,accent=LIME)}<b style="font-weight:600">{x}</b> {y}</div>' for x,y in (tools or []))}
<div style="display:flex;gap:16px;align-items:flex-start"><span style="flex:none;margin-top:4px">{img(LG+"/chatgpt.svg",34)}</span><div style="font-size:25px;line-height:38px;color:#0D0D0D">{a}</div></div>
</div></div>'''
    return body
def claude(q, tools, a, w=900):
    """Claude-style window: warm background, tool chips (MCP), answer."""
    chips="".join(f'<div style="display:inline-flex;align-items:center;gap:10px;background:#fff;border:1px solid #E5E0D5;border-radius:12px;padding:10px 16px;font:500 21px Inter;color:#3D3929">{SYM(20,dots=NAVY,accent=LIME)}<b style="font-weight:600">{s}</b> {t}</div>' for s,t in tools)
    return f'''<div style="background:#FAF9F5;border-radius:28px;overflow:hidden;font-family:Inter">
<div style="height:70px;display:flex;align-items:center;gap:12px;padding:0 28px;border-bottom:1px solid #EAE6DC;font:600 24px Inter;color:#3D3929">{img(LG+"/claude.svg",30)} Claude</div>
<div style="padding:30px 32px;display:grid;gap:22px">
<div style="justify-self:end;background:#F0EEE6;border-radius:20px;padding:18px 24px;font-size:25px;color:#3D3929;max-width:640px">{q}</div>
<div style="display:flex;flex-direction:column;gap:10px;align-items:flex-start">{chips}</div>
<div style="font-size:25px;line-height:38px;color:#3D3929">{a}</div>
</div></div>'''
def email(frm, subj, rows, when="seg, 08:00"):
    r="".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:16px 0;border-top:1px solid #EEF0EF;font-size:23px;color:#33414A"><span>{k}</span><b style="color:{NAVY}">{v}</b></div>' for k,v in rows)
    return f'''<div style="background:#fff;border-radius:28px;overflow:hidden;font-family:Inter">
<div style="padding:26px 32px;border-bottom:1px solid #EEF0EF;display:flex;gap:18px;align-items:center"><img src="{AV}" style="width:58px;height:58px;border-radius:50%"><div style="flex:1"><div style="font:600 24px Inter;color:#111">{frm}</div><div style="font-size:20px;color:#6B767D">para diretoria@suaempresa.com.br</div></div><div style="font-size:20px;color:#6B767D">{when}</div></div>
<div style="padding:26px 32px 30px"><div style="font:600 30px 'Plus Jakarta Sans';color:{NAVY}">{subj}</div><div style="margin-top:14px">{r}</div></div></div>'''
def wa_notif(text, name="4metrics", t="agora"):
    return f'''<div style="background:rgba(255,255,255,.96);border-radius:30px;padding:22px 26px;display:flex;gap:18px;align-items:flex-start;font-family:Inter;box-shadow:0 30px 80px rgba(0,0,0,.35)">
<div style="position:relative;flex:none"><img src="{AV}" style="width:64px;height:64px;border-radius:16px">
<span style="position:absolute;right:-8px;bottom:-8px;background:#fff;border-radius:50%;padding:3px">{lg("whatsapp",24)}</span></div>
<div style="flex:1"><div style="display:flex;justify-content:space-between"><b style="font:600 24px Inter;color:#111">{name}</b><span style="font-size:20px;color:#6B767D">{t}</span></div>
<div style="font-size:23px;line-height:33px;color:#33414A;margin-top:4px">{text}</div></div></div>'''
def raw(html,l,t,w): return f'<div class=pc style="left:{l}px;top:{t}px;width:{w}px">{html}</div>'
