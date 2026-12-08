# Inlines skills.js and skills_ski.js into app.html -> index.html. Run after editing any of them, and bump VERSION in sw.js.
h=open('app.html').read();open('index.html','w').write(h.replace('/*__SKILLS__*/',open('skills.js').read()+'\n'+open('skills_ski.js').read()))
