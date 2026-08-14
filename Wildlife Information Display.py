import pygame

pygame.init()

# Create the window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Wildlife Information Display")

# Load and resize the background
background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (800, 600))

# Load and resize the tiger
tiger = pygame.image.load("tiger.png")
tiger = pygame.transform.scale(tiger, (200, 150))

# Main game loop
running = True

while running:

    # Check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Display background
    screen.blit(background, (0, 0))

    # Display tiger - slightly lower
    screen.blit(tiger, (300, 420))

    # Update the screen
    pygame.display.update()

# Quit Pygame
pygame.quit()