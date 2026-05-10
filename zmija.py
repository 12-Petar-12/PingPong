import pygame as pg
import random
pg.init()
dimenzija=25
vel_kvadrata=20
prozor=pg.display.set_mode((dimenzija*vel_kvadrata,dimenzija*vel_kvadrata))
sat=pg.time.Clock()
pg.display.set_caption("Igra Zmije")
zmija=[(1,1),(1,2),(2,2),(3,2)]
pravac="DOLE"
hrana=(12,12)
program_radi=True
while program_radi:
    promenili_pravac=False
    for dogadjaj in pg.event.get():
        if dogadjaj.type==pg.QUIT:
            program_radi=False
        if dogadjaj.type==pg.KEYDOWN and promenili_pravac==False:
            taster=dogadjaj.key
            if taster==pg.K_LEFT and pravac != "DESNO":
                pravac="LEVO"
                promenili_pravac=True
            if taster==pg.K_RIGHT and pravac != "LEVO":
                pravac="DESNO"
                promenili_pravac=True
            if taster==pg.K_UP and pravac != "DOLE":
                pravac="GORE"
                promenili_pravac=True
            if taster==pg.K_DOWN and pravac != "GORE":
                pravac="DOLE"
                promenili_pravac=True
    stara_glava=zmija[-1]
    red,kolona=stara_glava
    if pravac=="DOLE":
        red+=1
    if pravac=="GORE":
        red-=1
    if pravac=="LEVO":
        kolona-=1
    if pravac=="DESNO":
        kolona+=1
    nova_glava=(red,kolona)
    if red <0 or kolona<0 or red>= dimenzija or kolona>=dimenzija or nova_glava in zmija:
        font=pg.font.SysFont("Arial",50)
        text=font.render("Game Over",True,pg.Color("White"),pg.Color("Blue"))
        prozor.blit(text,(120,220))
        pg.display.flip()
        pg.time.wait(2000)
        print("Final score:", (len(zmija)-4)*100)
        pg.quit()
        exit(0)
    zmija.append(nova_glava)
    if nova_glava==hrana:
        print((len(zmija)-4)*100)
        pg.display.set_caption("Zmija i Score:" + str((len(zmija)-4)*100))
        while hrana in zmija:
            hrana=random.randint(0,24),random.randint(0,24)
        while hrana in zmija:
            hrana = (random.randint(0, dimenzija-1), random.randint(0, dimenzija-1))
    else:
        zmija.pop(0)
    prozor.fill((0,0,0))
    pg.draw.circle(prozor,(255,0,0),
                   (hrana[1]*vel_kvadrata+vel_kvadrata//2,hrana[0]*vel_kvadrata+vel_kvadrata//2),
                   vel_kvadrata//2)
    for komad_zmije in zmija:
        red,kolona=komad_zmije
        pg.draw.rect(prozor,(255,255,255),
                     (kolona*vel_kvadrata,red*vel_kvadrata,vel_kvadrata,vel_kvadrata))
    pg.display.flip()
    sat.tick(8)
pg.quit()