import pygame
import sys
pygame.init()
#ウィンドウ設定
screen_width = 800
screen_height = 800
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("オセロ")
#マス設定
square_num=8
square_size=screen_width//square_num 
FPS=60
clock = pygame.time.Clock()
#色
black = (0,0,0)
white = (255,255,255)
red = (255,0,0)
green = (0,128,0)
blue = (0,0,255)
yellow = (255,255,0)
def draw_grid():
    #直線を描画
    for i in range(8):
        #横線
        pygame.draw.line(screen,black,(0,i*square_size),(screen_width,i*square_size),3)
        #縦線
        pygame.draw.line(screen,black,(i*square_size,0),(i*square_size , screen_height),3)
#盤面(黒1,白-1)      
board=[
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,-1,1,0,0,0],
    [0,0,0,1,-1,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0]]
#player
player=1
V_dire=[
    (-1,-1),
    (0,-1),
    (1,-1),
    (-1,0),
    (1,0),
    (-1,1),
    (0,1),
    (1,1)]
def draw_board():             
     #盤面の描画
    for i, row in enumerate(board):
     for j,col in enumerate(row):
       if col == 1:
           pygame.draw.circle(screen,black,(j*square_size+50,i*square_size+50),45)
       elif col == -1: 
           pygame.draw.circle(screen,white,(j*square_size+50,i*square_size+50),45)
def get_can_on_stone():
     #石を置く場所を記憶
    can_on_stone=[]
    for row in range(square_num):
        for col in range(square_num):
            #石が無いところだけ
            if board[row][col]==0:
                for vx,vy in V_dire:
                    x= vx + col
                    y= vy + row
                    #盤面の範囲内かつプレイヤーの石と異なる場合はその方向を続ける
                    if 0<=x<square_num and 0<=y<square_num and board[y][x] ==-player:
                        while True:
                            x+=vx
                            y+=vy
                            if 0<=x<square_num and 0<=y<square_num and board[y][x] ==-player:
                                continue
                            elif 0<=x<square_num and 0<=y<square_num and board[y][x] ==player:
                                can_on_stone.append((col,row))
                                break
                            else:
                                break
    return can_on_stone 
def number_s():
    n=1
    #石を置く番号を振る
    for y in range(square_num):
        for x in range(square_num):
            if (x,y) in V:
                count_n=font2.render("{}".format(n),False,yellow,green)
                if n<10:
                    #count_n=font2.render("{}".format(n),False,yellow,green)   
                    screen.blit(count_n,(x*square_size+36,y*square_size+28))
                else:
                    screen.blit(count_n,(x*square_size+23,y*square_size+28))
                        
                n+=1
#石をひっくり返す
def flip_stone(col,row):
    for vx,vy in V_dire:
        flip_list=[]
        x= vx + col
        y= vy + row
        while 0<=x<square_num and 0<=y<square_num and board[y][x] ==-player:
            flip_list.append((x,y))
            x+=vx
            y+=vy
            if 0<=x<square_num and 0<=y<square_num and board[y][x] ==player:
                for flip_x,flip_y in flip_list:
                    board[flip_y][flip_x]= player
game_over=False
pass_num=0    
#フォント設定
font= pygame.font.SysFont(None,100,bold=False,italic=False) 
font2= pygame.font.SysFont(None,70,bold=False,italic=False) 
font3= pygame.font.SysFont(None,30,bold=False,italic=False)
black_win=font.render("Black Won!!",False,black,yellow) 
white_win=font.render("White Won!!",False,white,blue)               
draw=font.render ("Draw...!!",False,blue,yellow)           
reset_surface=font.render("ClicktoReset!!",False,black,red )            
pass_surface=font2.render("pass",False,yellow,red) 
black_turn=font3.render("Black turn",False,black,yellow) 
white_turn=font3.render("White turn",False,white,blue) 
           
run=True
start_time = None
while run:
    #背景を緑
    screen.fill(green)
    #直線描画
    draw_grid()
    #盤面描画
    draw_board()
    #石を置く場所を記憶
    can_on_stone=get_can_on_stone()
    V=set()
    for x,y in can_on_stone:
        pygame.draw.circle(screen,yellow,(x*square_size+50,y*square_size+50),45,3)
        V.add((x,y))
    number_s()
    #for x,y in (V):
       # count_n=font2.render("{}".format(n),False,yellow,green)   
      #  screen.blit(count_n,(x*square_size+32,y*square_size+30))
       # n+=1
        
        
    #どっちのターンか
    if player==1 and game_over!=True:
        screen.blit(black_turn,(698,0))  
    elif player==-1 and game_over!=True:
        screen.blit(white_turn,(698,0))  
          
    #置けない場合はパス
    if len(can_on_stone)<1: 
        if start_time == None:
            start_time = pygame.time.get_ticks()

        elapsed_time = pygame.time.get_ticks() - start_time
        if elapsed_time<=1600 and game_over != True and pass_num<1:
            screen.blit(pass_surface,(200,200))
        else:
            player*=-1  
            pass_num+=1
            start_time = None
            
    #ゲームオーバー    
    if pass_num>1:
        pass_num=2 
        player=0
        game_over=True 
    #勝敗
    black_num=0
    white_num=0   
    if game_over:
        black_num=sum(row.count(1)for row in board)
        white_num=sum(row.count(-1)for row in board)
        if black_num>white_num:
            screen.blit(black_win,(200,200))
        elif black_num<white_num:
            screen.blit(white_win,(200,200))
        else:
            screen.blit(draw,(230,200))  
        screen.blit(reset_surface,(180,400))       
                
    #イベントの取得
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run=False
        #マウスクリック
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_over==False:
                mx,my = pygame.mouse.get_pos()
                x=mx//square_size
                y=my//square_size
                if board[y][x] ==0 and (x,y) in can_on_stone:
                    #石をひっくり返す
                    flip_stone(x,y)
                    board[y][x]=player
                    player*=-1
                    pass_num=0
            else:
                board=[
                    [0,0,0,0,0,0,0,0],
                    [0,0,0,0,0,0,0,0],
                    [0,0,0,0,0,0,0,0],
                    [0,0,0,-1,1,0,0,0],
                    [0,0,0,1,-1,0,0,0],
                    [0,0,0,0,0,0,0,0],
                    [0,0,0,0,0,0,0,0],
                    [0,0,0,0,0,0,0,0]]
                player=1
                game_over=False
                pass_num=0
                        
    pygame.display.update()
    clock.tick(FPS)
pygame.quit()                
            
        