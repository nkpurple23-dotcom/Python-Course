import pygame
done=False
def main():
    global done
    pygame.init()
    screen_width=500
    screen_height=500
    window=pygame.display.set_mode((screen_width,screen_height))
    pygame.display.set_caption("Welcome")
    colors={"id1":pygame.Color("white"),"id2":pygame.Color("purple"), "id3":pygame.Color("red"),"id4":pygame.Color("green"), "id5":pygame.Color("blue")}
    currentcolor=colors["id1"]
    x=100
    y=100
    width=400
    height=300
    clock=pygame.time.Clock()
    while not done:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                done=True
        call=pygame.key.get_pressed()
        if call[pygame.K_DOWN]:
            y+=3
        elif call[pygame.K_UP]:
            y-=3
        elif call[pygame.K_LEFT]:
            x-=3
        elif call[pygame.K_RIGHT]:
            x+=3
        x=min(max(0,x),screen_width-width)
        y=min(max(0,y),screen_height-height)
        if x==screen_width-width:
            currentcolor=colors["id2"]
        elif x==0:
            currentcolor=colors["id3"]
        elif y==screen_height-height:
            currentcolor=colors["id4"]
        elif y==0:
            currentcolor=colors["id5"]
        else:
            currentcolor=colors["id1"]
        window.fill((0,0,0))
        pygame.draw.rect(window,currentcolor,(x,y,width,height))
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()
if __name__=="__main__":
    main()