"""
Chess Game with Minimax AI
- Easy / Medium / Hard difficulty
- Play vs Bot or Play vs Friend
Run: python chess_minimax.py
Requires: pip install pygame
"""

import pygame
import sys
import copy
import math

# ── Constants ──────────────────────────────────────────────────────────────────
WIDTH, HEIGHT = 640, 680
SQ = 80
FPS = 60

WHITE_SQ  = (240, 217, 181)
BROWN_SQ  = (181, 136, 99)
HIGHLIGHT = (186, 202, 68)
SELECTED  = (106, 135, 73)
BG        = (20, 20, 30)
TEXT_CLR  = (230, 230, 230)
ACCENT    = (100, 160, 255)
BTN_CLR   = (45, 45, 65)
BTN_HOV   = (65, 65, 95)
BTN_ACT   = (80, 120, 200)

PAWN, KNIGHT, BISHOP, ROOK, QUEEN, KING = 1, 2, 3, 4, 5, 6

PIECE_UNICODE = {
    (PAWN,True):'P',(PAWN,False):'p',
    (KNIGHT,True):'N',(KNIGHT,False):'n',
    (BISHOP,True):'B',(BISHOP,False):'b',
    (ROOK,True):'R',(ROOK,False):'r',
    (QUEEN,True):'Q',(QUEEN,False):'q',
    (KING,True):'K',(KING,False):'k',
}

try:
    _test_font = None
    _uc = {
        (PAWN,True):'♙',(PAWN,False):'♟',
        (KNIGHT,True):'♘',(KNIGHT,False):'♞',
        (BISHOP,True):'♗',(BISHOP,False):'♝',
        (ROOK,True):'♖',(ROOK,False):'♜',
        (QUEEN,True):'♕',(QUEEN,False):'♛',
        (KING,True):'♔',(KING,False):'♚',
    }
    PIECE_UNICODE = _uc
except:
    pass

PIECE_VALUE = {PAWN:100, KNIGHT:320, BISHOP:330, ROOK:500, QUEEN:900, KING:20000}

PST = {
    PAWN:[
        [0,0,0,0,0,0,0,0],[50,50,50,50,50,50,50,50],
        [10,10,20,30,30,20,10,10],[5,5,10,25,25,10,5,5],
        [0,0,0,20,20,0,0,0],[5,-5,-10,0,0,-10,-5,5],
        [5,10,10,-20,-20,10,10,5],[0,0,0,0,0,0,0,0],
    ],
    KNIGHT:[
        [-50,-40,-30,-30,-30,-30,-40,-50],[-40,-20,0,0,0,0,-20,-40],
        [-30,0,10,15,15,10,0,-30],[-30,5,15,20,20,15,5,-30],
        [-30,0,15,20,20,15,0,-30],[-30,5,10,15,15,10,5,-30],
        [-40,-20,0,5,5,0,-20,-40],[-50,-40,-30,-30,-30,-30,-40,-50],
    ],
    BISHOP:[
        [-20,-10,-10,-10,-10,-10,-10,-20],[-10,0,0,0,0,0,0,-10],
        [-10,0,5,10,10,5,0,-10],[-10,5,5,10,10,5,5,-10],
        [-10,0,10,10,10,10,0,-10],[-10,10,10,10,10,10,10,-10],
        [-10,5,0,0,0,0,5,-10],[-20,-10,-10,-10,-10,-10,-10,-20],
    ],
    ROOK:[
        [0,0,0,0,0,0,0,0],[5,10,10,10,10,10,10,5],
        [-5,0,0,0,0,0,0,-5],[-5,0,0,0,0,0,0,-5],
        [-5,0,0,0,0,0,0,-5],[-5,0,0,0,0,0,0,-5],
        [-5,0,0,0,0,0,0,-5],[0,0,0,5,5,0,0,0],
    ],
    QUEEN:[
        [-20,-10,-10,-5,-5,-10,-10,-20],[-10,0,0,0,0,0,0,-10],
        [-10,0,5,5,5,5,0,-10],[-5,0,5,5,5,5,0,-5],
        [0,0,5,5,5,5,0,-5],[-10,5,5,5,5,5,0,-10],
        [-10,0,5,0,0,0,0,-10],[-20,-10,-10,-5,-5,-10,-10,-20],
    ],
    KING:[
        [-30,-40,-40,-50,-50,-40,-40,-30],[-30,-40,-40,-50,-50,-40,-40,-30],
        [-30,-40,-40,-50,-50,-40,-40,-30],[-30,-40,-40,-50,-50,-40,-40,-30],
        [-20,-30,-30,-40,-40,-30,-30,-20],[-10,-20,-20,-20,-20,-20,-20,-10],
        [20,20,0,0,0,0,20,20],[20,30,10,0,0,10,30,20],
    ],
}

DIFFICULTY = {'Easy':1, 'Medium':3, 'Hard':4}

# ── Chess Logic ────────────────────────────────────────────────────────────────
def initial_board():
    b = [[0]*8 for _ in range(8)]
    back = [ROOK,KNIGHT,BISHOP,QUEEN,KING,BISHOP,KNIGHT,ROOK]
    for c in range(8):
        b[0][c]=-back[c]; b[1][c]=-PAWN
        b[6][c]=PAWN;      b[7][c]=back[c]
    return b

def is_white(p): return p>0
def piece_type(p): return abs(p)
def in_bounds(r,c): return 0<=r<8 and 0<=c<8

def raw_moves(board,r,c,ep=None,castling=None):
    p=board[r][c]
    if p==0: return []
    w=is_white(p); pt=piece_type(p); moves=[]
    def slide(dr,dc):
        nr,nc=r+dr,c+dc
        while in_bounds(nr,nc):
            t=board[nr][nc]
            if t==0: moves.append((r,c,nr,nc))
            elif is_white(t)!=w: moves.append((r,c,nr,nc)); break
            else: break
            nr+=dr; nc+=dc
    def jump(dr,dc):
        nr,nc=r+dr,c+dc
        if in_bounds(nr,nc):
            t=board[nr][nc]
            if t==0 or is_white(t)!=w: moves.append((r,c,nr,nc))
    if pt==PAWN:
        d=-1 if w else 1; sr=6 if w else 1
        if in_bounds(r+d,c) and board[r+d][c]==0:
            moves.append((r,c,r+d,c))
            if r==sr and board[r+2*d][c]==0: moves.append((r,c,r+2*d,c))
        for dc in[-1,1]:
            nr,nc=r+d,c+dc
            if in_bounds(nr,nc):
                t=board[nr][nc]
                if t!=0 and is_white(t)!=w: moves.append((r,c,nr,nc))
                if ep and (nr,nc)==ep: moves.append((r,c,nr,nc,'ep'))
    elif pt==KNIGHT:
        for dr,dc in[(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]: jump(dr,dc)
    elif pt==BISHOP:
        for dr,dc in[(-1,-1),(-1,1),(1,-1),(1,1)]: slide(dr,dc)
    elif pt==ROOK:
        for dr,dc in[(-1,0),(1,0),(0,-1),(0,1)]: slide(dr,dc)
    elif pt==QUEEN:
        for dr,dc in[(-1,-1),(-1,1),(1,-1),(1,1),(-1,0),(1,0),(0,-1),(0,1)]: slide(dr,dc)
    elif pt==KING:
        for dr,dc in[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]: jump(dr,dc)
        if castling:
            row=7 if w else 0
            if r==row:
                ks='K' if w else 'k'; qs='Q' if w else 'q'
                if ks in castling and board[row][5]==0 and board[row][6]==0:
                    moves.append((r,c,row,6,'castle_k'))
                if qs in castling and board[row][3]==0 and board[row][2]==0 and board[row][1]==0:
                    moves.append((r,c,row,2,'castle_q'))
    return moves

def find_king(board,w):
    t=KING if w else -KING
    for r in range(8):
        for c in range(8):
            if board[r][c]==t: return r,c
    return None

def is_attacked(board,r,c,by_w):
    for sr in range(8):
        for sc in range(8):
            p=board[sr][sc]
            if p==0 or is_white(p)!=by_w: continue
            for m in raw_moves(board,sr,sc):
                if m[2]==r and m[3]==c: return True
    return False

def apply_move(board,move,ep,castling):
    b=copy.deepcopy(board)
    r,c,nr,nc=move[0],move[1],move[2],move[3]
    flag=move[4] if len(move)>4 else None
    p=b[r][c]; w=is_white(p); pt=piece_type(p)
    new_ep=None; new_cs=set(castling) if castling else set()
    if flag=='ep':
        b[nr][nc]=p; b[r][c]=0; b[r][nc]=0
    elif flag=='castle_k':
        row=7 if w else 0
        b[row][6]=p; b[row][4]=0; b[row][5]=ROOK if w else -ROOK; b[row][7]=0
    elif flag=='castle_q':
        row=7 if w else 0
        b[row][2]=p; b[row][4]=0; b[row][3]=ROOK if w else -ROOK; b[row][0]=0
    else:
        b[nr][nc]=p; b[r][c]=0
        if pt==PAWN and (nr==0 or nr==7): b[nr][nc]=QUEEN if w else -QUEEN
    if pt==PAWN and abs(nr-r)==2: new_ep=((r+nr)//2,c)
    if pt==KING: new_cs.discard('K' if w else 'k'); new_cs.discard('Q' if w else 'q')
    for sq,right in[((7,0),'Q'),((7,7),'K'),((0,0),'q'),((0,7),'k')]:
        if (r,c)==sq or (nr,nc)==sq: new_cs.discard(right)
    return b,new_ep,new_cs

def legal_moves(board,w,ep=None,castling=None):
    moves=[]
    for r in range(8):
        for c in range(8):
            p=board[r][c]
            if p==0 or is_white(p)!=w: continue
            for m in raw_moves(board,r,c,ep,castling):
                nb,_,_=apply_move(board,m,ep,castling)
                kr,kc=find_king(nb,w)
                if kr is not None and not is_attacked(nb,kr,kc,not w): moves.append(m)
    return moves

def in_check(board,w):
    pos=find_king(board,w)
    if pos is None: return False
    return is_attacked(board,pos[0],pos[1],not w)

def evaluate(board):
    score=0
    for r in range(8):
        for c in range(8):
            p=board[r][c]
            if p==0: continue
            pt=piece_type(p); w=is_white(p)
            pst_r=r if w else 7-r
            score+=(PIECE_VALUE[pt]+PST.get(pt,[[0]*8]*8)[pst_r][c])*(1 if w else -1)
    return score

def minimax(board,depth,alpha,beta,maximizing,ep,castling):
    moves=legal_moves(board,maximizing,ep,castling)
    if depth==0 or not moves: return evaluate(board),None
    best_move=None
    if maximizing:
        best=-math.inf
        for m in moves:
            nb,nep,ncs=apply_move(board,m,ep,castling)
            val,_=minimax(nb,depth-1,alpha,beta,False,nep,ncs)
            if val>best: best=val; best_move=m
            alpha=max(alpha,val)
            if beta<=alpha: break
        return best,best_move
    else:
        best=math.inf
        for m in moves:
            nb,nep,ncs=apply_move(board,m,ep,castling)
            val,_=minimax(nb,depth-1,alpha,beta,True,nep,ncs)
            if val<best: best=val; best_move=m
            beta=min(beta,val)
            if beta<=alpha: break
        return best,best_move

# ── UI ─────────────────────────────────────────────────────────────────────────
class Button:
    def __init__(self,x,y,w,h,text,act_color=BTN_ACT):
        self.rect=pygame.Rect(x,y,w,h)
        self.text=text; self.act_color=act_color
        self.hovered=False; self.active=False
    def draw(self,screen,font):
        col=self.act_color if self.active else (BTN_HOV if self.hovered else BTN_CLR)
        pygame.draw.rect(screen,col,self.rect,border_radius=10)
        pygame.draw.rect(screen,ACCENT,self.rect,2,border_radius=10)
        t=font.render(self.text,True,TEXT_CLR)
        screen.blit(t,(self.rect.centerx-t.get_width()//2,self.rect.centery-t.get_height()//2))
    def update(self,pos): self.hovered=self.rect.collidepoint(pos)
    def clicked(self,pos): return self.rect.collidepoint(pos)

def draw_bg(screen):
    for y in range(HEIGHT):
        c=int(20+(y/HEIGHT)*15)
        pygame.draw.line(screen,(c,c,c+10),(0,y),(WIDTH,y))

def menu_screen(screen,clock):
    pygame.display.set_caption("Chess — Main Menu")
    try: tf=pygame.font.SysFont('Georgia',50,bold=True)
    except: tf=pygame.font.SysFont('Arial',50,bold=True)
    sf=pygame.font.SysFont('Arial',20)
    bf=pygame.font.SysFont('Arial',20,bold=True)

    btn_bot   =Button(175,220,290,52,"  Play vs Bot")
    btn_friend=Button(175,285,290,52,"  Play vs Friend")
    btn_easy  =Button(70, 405,155,48,"Easy",   act_color=(50,160,50))
    btn_med   =Button(245,405,155,48,"Medium", act_color=(180,140,20))
    btn_hard  =Button(420,405,155,48,"Hard",   act_color=(180,40,40))
    btn_start =Button(195,510,250,58,"  Start Game")

    mode=None; diff=None

    while True:
        pos=pygame.mouse.get_pos()
        draw_bg(screen)

        # Title
        t=tf.render("♟ CHESS", True, TEXT_CLR)
        screen.blit(t,(WIDTH//2-t.get_width()//2,50))
        s=sf.render("Minimax AI  •  Alpha-Beta Pruning",True,(140,140,190))
        screen.blit(s,(WIDTH//2-s.get_width()//2,110))

        # Labels
        for txt,y in[("── Select Mode ──",175),("── Select Difficulty ──",365)]:
            l=sf.render(txt,True,ACCENT)
            screen.blit(l,(WIDTH//2-l.get_width()//2,y))

        btn_bot.active=(mode=='bot')
        btn_friend.active=(mode=='friend')
        btn_easy.active=(diff=='Easy')
        btn_med.active=(diff=='Medium')
        btn_hard.active=(diff=='Hard')

        can_start=(mode=='friend') or (mode=='bot' and diff)
        btn_start.active=bool(can_start)

        for b in[btn_bot,btn_friend,btn_easy,btn_med,btn_hard,btn_start]:
            b.update(pos); b.draw(screen,bf)

        if mode=='friend':
            n=sf.render("(Difficulty not needed for 2-player mode)",True,(110,110,150))
            screen.blit(n,(WIDTH//2-n.get_width()//2,465))

        hint=sf.render("R = Restart   M = Back to Menu",True,(80,80,110))
        screen.blit(hint,(WIDTH//2-hint.get_width()//2,645))

        for e in pygame.event.get():
            if e.type==pygame.QUIT: pygame.quit(); sys.exit()
            if e.type==pygame.MOUSEBUTTONDOWN:
                if btn_bot.clicked(pos):    mode='bot'
                if btn_friend.clicked(pos): mode='friend'
                if btn_easy.clicked(pos):   diff='Easy'
                if btn_med.clicked(pos):    diff='Medium'
                if btn_hard.clicked(pos):   diff='Hard'
                if btn_start.clicked(pos) and can_start:
                    return mode,diff

        pygame.display.flip(); clock.tick(FPS)

def draw_board(screen,board,selected,highlights,check_sq,pf,sf):
    for r in range(8):
        for c in range(8):
            col=WHITE_SQ if (r+c)%2==0 else BROWN_SQ
            if (r,c) in highlights: col=HIGHLIGHT
            if selected and (r,c)==selected: col=SELECTED
            pygame.draw.rect(screen,col,(c*SQ,r*SQ,SQ,SQ))
            if check_sq and (r,c)==check_sq:
                s=pygame.Surface((SQ,SQ),pygame.SRCALPHA); s.fill((220,50,50,140))
                screen.blit(s,(c*SQ,r*SQ))
            p=board[r][c]
            if p!=0:
                pt=piece_type(p); w=is_white(p)
                ch=PIECE_UNICODE[(pt,w)]
                fg=(255,255,255) if w else (15,15,15)
                sh_c=(0,0,0) if w else (180,180,180)
                sh=pf.render(ch,True,sh_c); tx=pf.render(ch,True,fg)
                px=c*SQ+SQ//2-tx.get_width()//2; py=r*SQ+SQ//2-tx.get_height()//2
                screen.blit(sh,(px+2,py+2)); screen.blit(tx,(px,py))
    for i in range(8):
        screen.blit(sf.render(str(8-i),True,(100,100,100)),(2,i*SQ+2))
        screen.blit(sf.render(chr(ord('a')+i),True,(100,100,100)),(i*SQ+SQ-14,624))

def draw_status(screen,msg,info,font):
    pygame.draw.rect(screen,(12,12,22),(0,640,WIDTH,40))
    t=font.render(msg,True,TEXT_CLR)
    screen.blit(t,(10,649))
    i=font.render(info,True,(110,110,160))
    screen.blit(i,(WIDTH-i.get_width()-10,649))

# ── Game ───────────────────────────────────────────────────────────────────────
def game_loop(screen,clock,mode,diff):
    pygame.display.set_caption("Chess")
    try: pf=pygame.font.SysFont('Segoe UI Symbol',56)
    except: pf=pygame.font.SysFont('Arial',48)
    sf=pygame.font.SysFont('Arial',14)
    stf=pygame.font.SysFont('Arial',17)

    depth=DIFFICULTY.get(diff,3)
    info=f"{'vs Bot' if mode=='bot' else 'vs Friend'}  |  {diff if mode=='bot' else '2 Player'}"

    board=initial_board(); castling={'K','Q','k','q'}
    ep=None; wt=True; sel=None; vm=[]; status="White's turn"; over=False; ai_go=False

    while True:
        clock.tick(FPS)
        pos=pygame.mouse.get_pos()

        for e in pygame.event.get():
            if e.type==pygame.QUIT: pygame.quit(); sys.exit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_r: return 'restart'
                if e.key==pygame.K_m: return 'menu'

            if not over and e.type==pygame.MOUSEBUTTONDOWN:
                human=(mode=='friend') or (mode=='bot' and wt)
                if human and pos[1]<640:
                    cc=pos[0]//SQ; rr=pos[1]//SQ
                    if sel:
                        tgt=[m for m in vm if m[2]==rr and m[3]==cc]
                        if tgt:
                            board,ep,castling=apply_move(board,tgt[0],ep,castling)
                            sel=None; vm=[]; wt=not wt
                            nm=legal_moves(board,wt,ep,castling)
                            if not nm:
                                if in_check(board,wt):
                                    w=("Black" if wt else "White"); status=f"Checkmate! {w} wins!  (R/M)"
                                else: status="Stalemate! Draw!  (R/M)"
                                over=True
                            else:
                                if mode=='bot': status="AI thinking..."; ai_go=True
                                else:
                                    tn="White" if wt else "Black"
                                    status=f"{tn}'s turn"+(" — Check!" if in_check(board,wt) else "")
                        else:
                            p=board[rr][cc]
                            if p!=0 and is_white(p)==wt:
                                sel=(rr,cc); vm=[m for m in legal_moves(board,wt,ep,castling) if m[0]==rr and m[1]==cc]
                            else: sel=None; vm=[]
                    else:
                        p=board[rr][cc]
                        if p!=0 and is_white(p)==wt:
                            sel=(rr,cc); vm=[m for m in legal_moves(board,wt,ep,castling) if m[0]==rr and m[1]==cc]

        if not over and mode=='bot' and not wt and ai_go:
            # Show "thinking" frame
            screen.fill(BG)
            csq=find_king(board,True) if in_check(board,True) else None
            draw_board(screen,board,sel,[(m[2],m[3]) for m in vm],csq,pf,sf)
            draw_status(screen,status,info,stf)
            pygame.display.flip(); pygame.event.pump()

            _,best=minimax(board,depth,-math.inf,math.inf,False,ep,castling)
            if best: board,ep,castling=apply_move(board,best,ep,castling)
            wt=True; ai_go=False
            wm=legal_moves(board,True,ep,castling)
            if not wm:
                status=("Checkmate! Black (AI) wins!  (R/M)" if in_check(board,True) else "Stalemate! Draw!  (R/M)")
                over=True
            else:
                status="Your turn (White)"+(" — Check!" if in_check(board,True) else "")

        screen.fill(BG)
        csq=None
        if in_check(board,True): csq=find_king(board,True)
        elif in_check(board,False): csq=find_king(board,False)
        draw_board(screen,board,sel,[(m[2],m[3]) for m in vm],csq,pf,sf)
        draw_status(screen,status,info,stf)
        pygame.display.flip()

# ── Main ───────────────────────────────────────────────────────────────────────
def main():
    pygame.init()
    screen=pygame.display.set_mode((WIDTH,HEIGHT))
    clock=pygame.time.Clock()
    while True:
        mode,diff=menu_screen(screen,clock)
        result=game_loop(screen,clock,mode,diff)
        # 'restart' re-launches same settings, 'menu' goes back

if __name__=='__main__':
    main()