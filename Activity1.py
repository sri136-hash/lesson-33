import pygame
pygame.init()
screen_width,screen_height=500,500
display_surface=pygame.display.set_mode(screen_width,screen_height)
pygame.display.set_caption("Codingal")

background_image=pygame.transform.scale(pygame.image.load("penguin.png").convert(),(screen_width,screen_height))
                                        
                                    
