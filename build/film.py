import subprocess, shutil, glob, re, os
R='/home/claude/adsadviser'
subprocess.run(['python3',R+'/build/build.py'],check=True,stdout=subprocess.DEVNULL)
shutil.rmtree(R+'/film_site',ignore_errors=True); shutil.copytree(R+'/site',R+'/film_site')
for f in ['kantumruy-pro','space-grotesk','inter','jetbrains-mono']: shutil.copytree('/tmp/npmw/node_modules/@fontsource/'+f,R+'/film_site/fonts/'+f)
km='/fonts/kantumruy-pro/files/kantumruy-pro-khmer-{w}-normal.woff2'
alias=''.join("@font-face{font-family:'%s';font-weight:%d;src:url(%s) format('woff2');unicode-range:U+1780-17FF,U+19E0-19FF,U+200C-200D,U+25CC}"%(fam,w,km.format(w=w)) for fam in ['JetBrains Mono','Inter','Space Grotesk'] for w in (400,500,600,700))
links=''.join(f'<link rel="stylesheet" href="/fonts/{f}/{w}.css">' for f,ws in [('kantumruy-pro',[300,400,500,600,700]),('space-grotesk',[500,600,700]),('inter',[400,500,600]),('jetbrains-mono',[400,500,600])] for w in ws)+'<style>'+alias+'</style>'
for p in glob.glob(R+'/film_site/**/*.html',recursive=True):
    s=open(p).read(); s=re.sub(r'<link[^>]*fonts\.googleapis\.com[^>]*>','',s); s=s.replace('</head>',links+'</head>',1); open(p,'w').write(s)
shutil.copytree(R+'/video/pages',R+'/film_site/video')
print('film ok')
