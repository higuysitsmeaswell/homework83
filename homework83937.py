import pygame, sys
pygame.init()
WIDTH,HEIGHT = 900,500
screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("blue")
pygame.display.set_caption("homework")
pygame.display.update()
def main():
    print("e")
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

if __name__ == "__main__":
    main()
