"""Original decorative line drawing of three research manuscripts. No plotted observations."""
from math import exp, sin, cos, pi


def plate():
    out = ['''<svg xmlns="http://www.w3.org/2000/svg" width="600" height="410" viewBox="0 0 600 410" fill="none" aria-hidden="true">
<defs>
 <pattern id="dots" width="15" height="15" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".83" fill="#969bb9" opacity=".65"/></pattern>
 <radialGradient id="fog"><stop offset=".45" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
 <mask id="fade"><rect width="600" height="410" fill="url(#fog)"/></mask>
 <linearGradient id="violet" x1="0" y1="0" x2="0.95" y2="0.6">
  <stop stop-color="#fff"/><stop offset="1" stop-color="#e8e6ff"/>
 </linearGradient>
 <linearGradient id="fill" x1="0" y1="1" x2="0.25" y2="0">
  <stop stop-color="#d7d2ff"/><stop offset=".4" stop-color="#a199f7"/><stop offset="1" stop-color="#5954d7"/>
 </linearGradient>
 <linearGradient id="aqua"><stop stop-color="#e0f4ef"/><stop offset="1" stop-color="#c1e9df"/></linearGradient>
 <linearGradient id="peach"><stop stop-color="#fff2e7"/><stop offset="1" stop-color="#ffd8be"/></linearGradient>
</defs>
<rect width="600" height="410" fill="url(#dots)" mask="url(#fade)"/>
<g stroke="#9c9eb5" stroke-dasharray="3 5" stroke-width="1.1">
<path d="M52 212 531 19M36 316 544 114M125 395 567 218M64 128 496 391M210 38 551 247M292 304V406M510 97v189M88 139v151M301 31v83"/>
</g>''']
    add=out.append

    def point(x,y):
        return f"{x:.2f},{y:.2f}"
    def plus(x,y):
        add(f'<path d="M{x-5} {y}h10M{x} {y-5}v10" stroke="#6f748c" stroke-width="1.1"/>')
    for a,b in ((63,133),(210,38),(526,52),(557,227),(87,297),(292,395),(490,353)):
        plus(a,b)
    # Project the three planes from a shared manuscript coordinate system.
    def p(u,v):
        return point(83+241*u+194*v,141-97*u+118*v)
    def path(points,attr):
        add('<path d="M'+' '.join(points)+'" '+attr+'/>')
    outline=[p(x,y)for x,y in ((0,0),(1,0),(1,1),(0,1),(0,0))]
    for offset,fill,ink,code in [(129,'peach','#b6623d',2),(66,'aqua','#16786d',1),(0,'violet','#4239ac',0)]:
        add(f'<g transform="translate(0 {offset})" stroke-linejoin="round" stroke-linecap="round">')
        path(outline, f'fill="{ink}" opacity=".22" transform="translate(0 6)"')
        path(outline, f'fill="url(#{fill})" stroke="{ink}" stroke-width="1.7"')
        path([p(.07,.10),p(.30,.10)], f'stroke="{ink}" stroke-width="3.6"')
        path([p(.07,.155),p(.21,.155)], f'stroke="{ink}" stroke-width="1.6"')
        for j,u in enumerate((.77,.82,.87)):
            add(f'<ellipse cx="0" cy="0" rx="3" ry="1.9" transform="translate({p(u,.10)})" fill="{ink}" />')
        for u,end in ((.065,.36),(.405,.64),(.68,.933)):
            for j,v in enumerate([.79,.837,.885,.933]):
                path([p(u,v),p(end-(.108 if j==3 else .055 if j==2 else 0),v)],f'stroke="{ink}" stroke-width="1.45" opacity=".8"')
        if code==2:
            for i in range(24):
                x=.06+i*.037
                h=.16+.09*cos(12*x)+.10*sin(25*x+.3)+.25*x
                path([p(x,.72),p(x+.023,.72),p(x+.023,.72-h),p(x,.72-h),p(x,.72)],f'fill="{ink}" stroke="{ink}" opacity=".75"')
        if code==1:
            for j in range(10):
                path([p(.07+.86*x/45,.61+.04*cos(x/3+j/4)-.024*j-.0025*x+.045*sin(x/7))for x in range(46)],
                     f'stroke="{ink}" stroke-width="1.25"')
        if code==0:
            path([p(.07,.22),p(.07,.72),p(.93,.72),p(.93,.22)],f'stroke="{ink}" stroke-width="1"')
            def mesh(i,j):
                t=i/48
                r=j/23
                u=.076+.845*t
                v=.22+.49*r
                height=80*exp(-21*(t-.60)**2-7*(r-.33)**2)+43*exp(-43*(t-.227)**2-13*(r-.62)**2)+19*exp(-87*(t-.89)**2-21*(r-.7)**2)+5*sin(8*t+4*r)**2
                return point(83+241*u+194*v,141-97*u+118*v-height)
            for j in range(23):
                path([mesh(i,j)for i in range(49)]+[mesh(i,j+1)for i in range(48,-1,-1)],f'fill="url(#fill)" stroke="{ink}" stroke-width=".88"')
            for i in range(49):
                path([mesh(i,j)for j in range(24)],'stroke="#352896" stroke-width=".78" opacity=".92"')
            for j in (0,23):
                path([mesh(i,j)for i in range(49)],'stroke="#33259e" stroke-width="1.8"')
        add('</g>')
    for v in [0,66,129]:
        add(f'<path d="M518 {162+v}h31" stroke="#8489a2" stroke-width="1.2" stroke-dasharray="2.5 3.5"/>')
    for idx,color in enumerate(('#5346d2','#168673','#c46938')):
        add(f'<circle cx="551" cy="{(162,228,291)[idx]}" r="4.1" fill="{color}"/>')
    add('<path d="M83 142v130M277 260v129M518 162v129" stroke="#5c6085" stroke-width="1" stroke-dasharray="3 5" opacity=".75"/>')
    return '\n'.join(out)+'\n</svg>\n'
